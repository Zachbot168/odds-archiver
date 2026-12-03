#!/usr/bin/env python3
"""OddsPapi free tier: Pinnacle / Novig / Polymarket US price history for NCAA women's basketball.

Free-plan facts (OddsPapi docs, read 2026-11-30): 250 requests a month;
/historical-odds does NOT use that quota, works only on finished fixtures,
takes at most 3 bookmakers per call, needs 5 s between calls, and has data
since January 2026. /fixtures does use the quota (one call per <=10-day window).

    export ODDSPAPI_KEY=...
    python oddspapi.py probe                        # ~3 quota requests, prints what the free tier returns
    python oddspapi.py history --from 2026-01-01 --to 2026-04-10   # backfill (resumable)
    python oddspapi.py history --days 2             # daily: games finished in the last 2 days

Writes the archiver odds format to data/odds/oddspapi_wncaab/YYYY-MM.csv
(bookmaker = OddsPapi slug, book_last_update = OddsPapi createdAt, tier = "history")
and raw JSON to data/raw/oddspapi/<month>/<fixtureId>.json.gz.
"""
from __future__ import annotations

import argparse
import datetime as dt
import gzip
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import free_sources as fs  # noqa: E402
from archiver import ODDS_FIELDS  # noqa: E402

BASE = "https://api.oddspapi.io/v4"
UTC = dt.timezone.utc
SPORT_ID = 11                 # basketball
TOURNAMENT = 21384            # NCAA Women, Regular Season (per OddsPapi's own blog)
TOURNAMENTS = [TOURNAMENT]
# Probe 2026-11-30: for NCAA women's games OddsPapi carries only exchanges and
# prediction markets (Kalshi, Novig, Polymarket US, Polymarket, Fanatics Markets,
# Crypto.com, Robinhood); Pinnacle and DraftKings appear on men's games only.
# Kalshi already comes free from Kalshi itself, so spend the 3 slots on the
# other two Illinois-legal exchanges plus Pinnacle for the occasional big game.
BOOKS = "pinnacle,novig.us,polymarket.us"
MARKET, HOME_OC, AWAY_OC = "111", "111", "112"   # winner incl. OT: 111 = participant1, 112 = participant2
SPORT_KEY = "oddspapi_wncaab"

# Other leagues: --league <name>. Tournament ids come from `python oddspapi.py find`.
# Each entry: (sportId, [tournamentIds], output sport_key, bookmakers <= 3).
LEAGUES = {
    "wncaab": (SPORT_ID, [TOURNAMENT], SPORT_KEY, BOOKS),
    # NCAA men's basketball regular season (id 648, see cmd_probe2). Pinnacle
    # prices it, so it anchors the Pinnacle-vs-exchange value test (2026-12-02).
    "ncaam": (11, [648], "oddspapi_ncaam", "pinnacle,novig.us,polymarket.us"),
    # Extra passes over the same games (no Pinnacle, so raw files get a books suffix).
    "ncaam_b2": (11, [648], "oddspapi_ncaam", "draftkings,fanduel,prophetx"),
    "ncaam_b3": (11, [648], "oddspapi_ncaam", "betmgm,caesars,betrivers"),
    # Ice hockey (sportId 15), ids from `find` on 2026-11-30. Market ids for
    # hockey are not confirmed, so these leagues write every base market
    # (3-digit id) with market = "oddspapi_<id>" and outcome = OddsPapi outcomeId.
    "shl": (15, [261], "oddspapi_shl", "pinnacle,draftkings,betrivers"),
    "liiga": (15, [134], "oddspapi_liiga", "pinnacle,draftkings,betrivers"),
    "del": (15, [225], "oddspapi_del", "pinnacle,draftkings,betrivers"),
    "swiss_nl": (15, [128], "oddspapi_swiss_nl", "pinnacle,draftkings,betrivers"),
    "czech_extraliga": (15, [237], "oddspapi_czech_extraliga", "pinnacle,draftkings,betrivers"),
    "allsvenskan": (15, [416], "oddspapi_allsvenskan", "pinnacle,draftkings,betrivers"),
}
# Tested 2026-12-01: for NCAA women's games OddsPapi history exists only for
# Kalshi (which we already get free from Kalshi); novig.us, polymarket.us,
# fanaticsmarkets, crypto.com, robinhood and pinnacle all return 404. So the
# daily job pulls hockey only.
DAILY = ["shl", "liiga", "del", "swiss_nl", "czech_extraliga", "allsvenskan"]
HOCKEY_NAMES = ["shl", "liiga", "del", "national league", "extraliga", "allsvenskan"]
_last_call: dict[str, float] = {}
SPACING = {"/historical-odds": 5.2, "/fixtures": 2.2, "/odds": 0.6}


def key() -> str:
    k = (os.environ.get("ODDSPAPI_KEY") or "").strip()
    if not k:
        sys.exit("ODDSPAPI_KEY not set: skipping OddsPapi.")
    return k


def get(path: str, **params):
    wait = SPACING.get(path, 1.1) - (time.time() - _last_call.get(path, 0))
    if wait > 0:
        time.sleep(wait)
    params["apiKey"] = key()
    url = f"{BASE}{path}?{urllib.parse.urlencode(params)}"
    attempt, waited = 0, 0.0
    while attempt < 8:   # 429s don't count: the key is shared, so just wait our turn
        _last_call[path] = time.time()
        try:
            req = urllib.request.Request(url, headers=fs.UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            body = e.read()[:300].decode("utf8", "replace")
            if e.code == 429:
                try:
                    ms = json.loads(body)["error"].get("retryMs", 6000)
                except Exception:
                    ms = 6000
                w = max(ms / 1000, SPACING.get(path, 1.1)) + 0.5
                waited += w
                if waited > 600:   # 10 min of 429s = monthly quota gone, not a busy key
                    raise RuntimeError(f"OddsPapi {path}: still 429 after 10 min ({body[:150]})")
                time.sleep(w)
                continue
            if e.code == 404:
                return None
            if e.code >= 500:
                attempt += 1
                time.sleep(10 * attempt)
                continue
            raise RuntimeError(f"OddsPapi {path} -> HTTP {e.code}: {body}") from None
        except urllib.error.URLError:
            attempt += 1
            time.sleep(5 * attempt)
    raise RuntimeError(f"OddsPapi {path} failed after retries")


FIXTURE_CACHE = Path(__file__).resolve().parent / "data" / "raw" / "oddspapi" / "fixtures"


def fixtures(start: dt.date, end: dt.date, tournament=None) -> list[dict]:
    """Fixture lists cost free-tier quota, so windows that ended over 3 days ago
    are cached on disk (a second bookmaker pass over the same dates is free)."""
    out, d = [], start
    while d <= end:
        e = min(d + dt.timedelta(days=9), end)
        tid = tournament or TOURNAMENT
        cache = FIXTURE_CACHE / f"{SPORT_ID}_{tid}_{d}_{e}.json"
        if cache.exists():
            j = json.loads(cache.read_text())
        else:
            j = get("/fixtures", tournamentId=tid, sportId=SPORT_ID,
                    **{"from": f"{d}T00:00:00Z", "to": f"{e}T23:59:59Z"}) or []
            if e < dt.date.today() - dt.timedelta(days=3):
                cache.parent.mkdir(parents=True, exist_ok=True)
                cache.write_text(json.dumps(j))
        out.extend(j)
        d = e + dt.timedelta(days=1)
    return out


def history_rows(fx: dict, hist: dict, now: dt.datetime) -> list[dict]:
    if SPORT_ID != 11:
        return generic_rows(fx, hist, now)
    rows = []
    home, away = fx.get("participant1Name", ""), fx.get("participant2Name", "")
    tip = fx.get("startTime", "")
    for slug, b in (hist.get("bookmakers") or {}).items():
        m = (b.get("markets") or {}).get(MARKET) or {}
        for oc, name in ((HOME_OC, home), (AWAY_OC, away)):
            snaps = ((m.get("outcomes") or {}).get(oc) or {}).get("players", {}).get("0") or []
            for s in sorted(snaps, key=lambda s: s.get("createdAt", "")):
                if not s.get("price"):
                    continue
                rows.append({"sport_key": SPORT_KEY, "event_id": fx["fixtureId"], "commence_time": tip,
                             "home_team": home, "away_team": away, "bookmaker": slug.split("+")[0],
                             "market": "h2h", "outcome": name, "point": "", "price": s["price"],
                             "book_last_update": s.get("createdAt", ""),
                             "captured_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "tier": "history"})
    return rows


def generic_rows(fx: dict, hist: dict, now: dt.datetime) -> list[dict]:
    rows = []
    home, away = fx.get("participant1Name", ""), fx.get("participant2Name", "")
    for slug, b in (hist.get("bookmakers") or {}).items():
        for mid, m in (b.get("markets") or {}).items():
            if len(str(mid)) != 3:
                continue
            for oc, o in (m.get("outcomes") or {}).items():
                for snap in sorted((o.get("players") or {}).get("0") or [], key=lambda x: x.get("createdAt", "")):
                    if not snap.get("price"):
                        continue
                    rows.append({"sport_key": SPORT_KEY, "event_id": fx["fixtureId"],
                                 "commence_time": fx.get("startTime", ""), "home_team": home, "away_team": away,
                                 "bookmaker": slug.split("+")[0], "market": f"oddspapi_{mid}", "outcome": oc,
                                 "point": "", "price": snap["price"], "book_last_update": snap.get("createdAt", ""),
                                 "captured_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "tier": "history"})
    return rows


def cmd_history(start: dt.date, end: dt.date, data: Path):
    now = dt.datetime.now(UTC)
    fxs = [f for t in TOURNAMENTS for f in fixtures(start, end, t) if f.get("statusId") == 2]
    print(f"{len(fxs)} finished fixtures {start}..{end}")
    stats = {"fixtures": len(fxs), "skipped_done": 0, "with_odds": 0, "rows": 0, "books": {}}
    for i, f in enumerate(sorted(fxs, key=lambda f: f.get("startTime", "")), 1):
        month = f.get("startTime", "")[:7]
        tag = "" if "pinnacle" in BOOKS else "__" + BOOKS.replace(",", "_")   # extra bookmaker passes
        raw_p = data / "raw" / "oddspapi" / month / f"{f['fixtureId']}{tag}.json.gz"
        if raw_p.exists():
            stats["skipped_done"] += 1
            continue
        if tag:   # extra passes only matter where Pinnacle (the anchor) has history
            main_p = data / "raw" / "oddspapi" / month / f"{f['fixtureId']}.json.gz"
            try:
                has_pin = "pinnacle" in ((json.load(gzip.open(main_p, "rt")).get("history") or {}).get("bookmakers") or {})
            except (OSError, ValueError):
                has_pin = False
            if not has_pin:
                stats["skipped_no_anchor"] = stats.get("skipped_no_anchor", 0) + 1
                continue
        h = get("/historical-odds", fixtureId=f["fixtureId"], bookmakers=BOOKS) or {}
        rows = history_rows(f, h, now)
        raw_p.parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(raw_p, "wt") as fh:
            json.dump({"fixture": f, "history": h}, fh)
        fs._append(data / "odds" / SPORT_KEY / f"{month}.csv", ODDS_FIELDS, rows)
        if rows:
            stats["with_odds"] += 1
        stats["rows"] += len(rows)
        for r in rows:
            stats["books"][r["bookmaker"]] = stats["books"].get(r["bookmaker"], 0) + 1
        if i % 100 == 0:
            print(f"  {i}/{len(fxs)} {stats}", flush=True)
    print(stats)


def cmd_probe():
    """Small check of what the free key returns. Prints shapes, never the key."""
    t = get("/tournaments", sportId=SPORT_ID) or []
    women = [x for x in t if "women" in (x.get("tournamentName") or "").lower() and "ncaa" in (x.get("tournamentName") or "").lower()]
    print("NCAA women tournaments:", [(x.get("tournamentId"), x.get("tournamentName")) for x in women])
    end = dt.date.today() - dt.timedelta(days=1)
    fx = fixtures(end - dt.timedelta(days=3), end)
    done = [f for f in fx if f.get("statusId") == 2 and f.get("hasOdds")]
    print(f"fixtures last 4 days: {len(fx)}, finished {sum(f.get('statusId') == 2 for f in fx)}, "
          f"finished with odds {len(done)}")
    if fx:
        print("sample fixture:", {k: fx[0].get(k) for k in ("fixtureId", "startTime", "participant1Name", "participant2Name", "statusId", "hasOdds")})
    for f in done[:3]:
        for books in (BOOKS, "fanduel,betmgm,bet365"):
            h = get("/historical-odds", fixtureId=f["fixtureId"], bookmakers=books) or {}
            bk = h.get("bookmakers") or {}
            summary = {}
            for slug, b in bk.items():
                mk = b.get("markets") or {}
                m = mk.get(MARKET) or {}
                n = {oc: len(((m.get("outcomes") or {}).get(oc) or {}).get("players", {}).get("0") or []) for oc in (HOME_OC, AWAY_OC)}
                summary[slug] = {"markets": list(mk)[:8], "snapshots_111": n}
            print(f"  {f['participant1Name']} v {f['participant2Name']} [{books}] -> {summary}")
            rows = history_rows(f, h, dt.datetime.now(UTC))
            if rows:
                print("   first/last:", rows[0]["bookmaker"], rows[0]["outcome"], rows[0]["price"], rows[0]["book_last_update"],
                      "|", rows[-1]["bookmaker"], rows[-1]["outcome"], rows[-1]["price"], rows[-1]["book_last_update"])


def cmd_probe2():
    """Where does the free tier have NCAA women's odds? (about 6 quota requests)"""
    today = dt.date.today()
    up = get("/fixtures", tournamentId=TOURNAMENT, sportId=SPORT_ID,
             **{"from": f"{today}T00:00:00Z", "to": f"{today + dt.timedelta(days=3)}T23:59:59Z"}) or []
    wo = [f for f in up if f.get("hasOdds")]
    print(f"upcoming 4 days: {len(up)} fixtures, {len(wo)} hasOdds")
    if wo:
        o = get("/odds", fixtureId=wo[0]["fixtureId"], oddsFormat="decimal") or {}
        bk = o.get("bookmakerOdds") or {}
        print(f"  current odds {wo[0]['participant1Name']} v {wo[0]['participant2Name']}: {len(bk)} books:",
              sorted(bk)[:60])
        print("  market ids at first book:", list((next(iter(bk.values()), {}).get("markets") or {}))[:10])
    for label, tid, day in (("NCAAW Feb 2026", TOURNAMENT, dt.date(2026, 2, 14)),
                            ("NCAAM Feb 2026", 648, dt.date(2026, 2, 14))):
        fx = get("/fixtures", tournamentId=tid, sportId=SPORT_ID,
                 **{"from": f"{day}T00:00:00Z", "to": f"{day}T23:59:59Z"}) or []
        print(f"{label}: {len(fx)} fixtures, hasOdds {sum(bool(f.get('hasOdds')) for f in fx)}")
        for f in fx[:2]:
            h = get("/historical-odds", fixtureId=f["fixtureId"], bookmakers=BOOKS) or {}
            bk = h.get("bookmakers") or {}
            print(f"  {f['participant1Name']} v {f['participant2Name']}: books {list(bk)}; markets",
                  {k: list((v.get('markets') or {}))[:6] for k, v in bk.items()})
            rows = history_rows(f, h, dt.datetime.now(UTC))
            by = {}
            for r in rows:
                by[r["bookmaker"]] = by.get(r["bookmaker"], 0) + 1
            print("   snapshots per book (market 111):", by,
                  "| last pinnacle:", [(r["outcome"], r["price"], r["book_last_update"]) for r in rows if r["bookmaker"] == "pinnacle"][-2:])


def cmd_find():
    """List ice hockey tournaments matching the hockey model's leagues, and which
    books price an upcoming game in each (about 2 quota requests per league)."""
    sports = get("/sports") or []
    hockey = [x for x in sports if "hockey" in (x.get("sportName") or "").lower() and "field" not in (x.get("sportName") or "").lower()]
    print("hockey sports:", [(x.get("sportId"), x.get("sportName")) for x in hockey])
    if not hockey:
        return
    sid = hockey[0]["sportId"]
    ts = get("/tournaments", sportId=sid) or []
    for x in ts:
        name = (x.get("tournamentName") or "") + " " + (x.get("categoryName") or "")
        if any(n in name.lower() for n in HOCKEY_NAMES):
            print(f"  {x.get('tournamentId')}: {x.get('tournamentName')} | {x.get('categoryName')} | future {x.get('futureFixtures')}")
    picks = {}
    for x in ts:
        nm = (x.get("tournamentName") or "").lower()
        for n in HOCKEY_NAMES:
            if n in nm and n not in picks and x.get("futureFixtures"):
                picks[n] = x
    today = dt.date.today()
    global SPORT_ID
    SPORT_ID = sid
    for n, x in picks.items():
        up = [f for f in fixtures(today, today + dt.timedelta(days=6), x["tournamentId"]) if f.get("hasOdds")]
        if not up:
            print(f"  {n}: no upcoming fixture with odds")
            continue
        o = get("/odds", fixtureId=up[0]["fixtureId"], oddsFormat="decimal") or {}
        print(f"  {n} ({x['tournamentId']}) books: {sorted(o.get('bookmakerOdds') or {})}")


def cmd_slugtest():
    """Which bookmaker slugs return history for NCAAW? (2 quota requests)"""
    day = dt.date(2026, 2, 14)
    fx = [f for f in fixtures(day, day) if f.get("statusId") == 2][:3]
    for f in fx:
        for books in ("polymarket.us", "polymarket", "fanaticsmarkets", "crypto.com", "robinhood", "pinnacle"):
            try:
                h = get("/historical-odds", fixtureId=f["fixtureId"], bookmakers=books)
            except RuntimeError as e:
                print(f"  {books}: {str(e)[:80]}")
                continue
            bk = (h or {}).get("bookmakers") or {}
            n = sum(len(((m.get("outcomes") or {}).get(oc) or {}).get("players", {}).get("0") or [])
                    for b in bk.values() for mid, m in (b.get("markets") or {}).items() if mid == MARKET
                    for oc in (HOME_OC, AWAY_OC))
            print(f"  {f['participant1Name'][:20]:<20} {books:<16} -> {'404/None' if h is None else list(bk)} snapshots={n}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["probe", "probe2", "history", "find", "slugtest"])
    ap.add_argument("--league", default="wncaab", help="key of LEAGUES (default wncaab)")
    ap.add_argument("--from", dest="start")
    ap.add_argument("--to", dest="end")
    ap.add_argument("--days", type=int, default=2)
    ap.add_argument("--data", default=str(Path(__file__).resolve().parent / "data"))
    a = ap.parse_args()
    key()
    global SPORT_ID, TOURNAMENTS, SPORT_KEY, BOOKS
    leagues = a.league.split(",")
    if a.cmd == "history" and len(leagues) > 1:   # run leagues one after another (shared rate limit)
        for lg in leagues:
            print(f"=== {lg} ===")
            SPORT_ID, TOURNAMENTS, SPORT_KEY, BOOKS = LEAGUES[lg]
            run_history(a)
        return
    SPORT_ID, TOURNAMENTS, SPORT_KEY, BOOKS = LEAGUES[leagues[0]]
    if a.cmd == "find":
        return cmd_find()
    if a.cmd == "slugtest":
        return cmd_slugtest()
    if a.cmd == "probe":
        return cmd_probe()
    if a.cmd == "probe2":
        return cmd_probe2()
    run_history(a)


def run_history(a):
    if a.start:
        start, end = dt.date.fromisoformat(a.start), dt.date.fromisoformat(a.end or str(dt.date.today()))
    else:
        end = dt.date.today()
        start = end - dt.timedelta(days=a.days)
    cmd_history(start, end, Path(a.data))


if __name__ == "__main__":
    main()
