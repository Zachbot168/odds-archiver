#!/usr/bin/env python3
"""One-off backfill: Kalshi price history for past NCAA women's basketball games.

    python backfill_kalshi.py --list                 # count settled games per month
    python backfill_kalshi.py --month 2026-03        # backfill one month (resumable)

For every settled game market in the series it pulls 1-minute candlesticks
(yes bid and yes ask) from market open to tip-off, matches the game to ESPN
for the real tip-off time and team names, and writes rows in the archiver's
odds format to data/odds/kalshi_wncaab/YYYY-MM.csv:

    bookmaker "kalshi"      price = 1 / yes_ask   (what you would pay, before Kalshi's fee)
    bookmaker "kalshi_mid"  price = 1 / mid(bid, ask)   (fair-ish reference)
    book_last_update = end of the 1-minute candle; tier = "backfill"

Only pre-game prices with a bid-ask spread of 10 cents or less are written,
one row per change. Games ESPN can't match
are listed in data/kalshi/KXNCAAWBGAME/backfill_unmatched.csv. Results go to
data/kalshi/KXNCAAWBGAME/backfill_results.csv. Raw candles are kept in
data/raw/kalshi_backfill/<month>/<event>.json.gz, which also makes reruns skip
finished games.

Kalshi moves older markets to its /historical endpoints; both are read.
No key or account is needed.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import free_sources as fs  # noqa: E402  (shared polite HTTP getter)
from archiver import ODDS_FIELDS  # noqa: E402

UTC = dt.timezone.utc
K = fs.KALSHI
SERIES = "KXNCAAWBGAME"
SPORT = "kalshi_wncaab"
ESPN_PATH = "basketball/womens-college-basketball"
MAX_SPREAD = 0.10  # ignore quotes wider than 10 cents: placeholder quotes, not a market
MONTHS = {m: i for i, m in enumerate(
    ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"], 1)}


def iso(t: dt.datetime) -> str:
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def pt(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def ticker_date(event_ticker: str) -> dt.date | None:
    m = re.search(r"-(\d\d)([A-Z]{3})(\d\d)", event_ticker)
    if not m or m.group(2) not in MONTHS:
        return None
    return dt.date(2000 + int(m.group(1)), MONTHS[m.group(2)], int(m.group(3)))


def all_settled_markets() -> list[dict]:
    """Settled markets from both the historical and the live endpoints."""
    out = {}
    for path, params in ((f"{K}/historical/markets", {"series_ticker": SERIES}),
                         (f"{K}/markets", {"series_ticker": SERIES, "status": "settled"})):
        cursor = None
        while True:
            p = dict(params, limit=1000)
            if cursor:
                p["cursor"] = cursor
            try:
                j = fs._get(path, p, pause=0.2)
            except Exception as e:  # historical tier may not exist for every series
                print(f"  {path}: {e}")
                break
            for m in j.get("markets", []):
                out[m["ticker"]] = m
            cursor = j.get("cursor")
            if not cursor or not j.get("markets"):
                break
    return list(out.values())


def by_event(markets: list[dict]) -> dict[str, list[dict]]:
    ev = {}
    for m in markets:
        ev.setdefault(m["event_ticker"], []).append(m)
    return ev


# ---------------------------------------------------------------- ESPN match
_espn_cache: dict[str, list[dict]] = {}


def espn_day(day: dt.date) -> list[dict]:
    k = day.strftime("%Y%m%d")
    if k not in _espn_cache:
        j = fs._get(f"{fs.ESPN}/{ESPN_PATH}/scoreboard", {"dates": k, "groups": 50, "limit": 500}, pause=0.2)
        games = []
        for e in j.get("events", []):
            c = e["competitions"][0]
            t = {x["homeAway"]: x for x in c.get("competitors", [])}
            if "home" not in t or "away" not in t:
                continue
            games.append({"id": e["id"], "start": e["date"],
                          "home": t["home"]["team"], "away": t["away"]["team"],
                          "home_score": t["home"].get("score"), "away_score": t["away"].get("score")})
        _espn_cache[k] = games
    return _espn_cache[k]


def _norm(s: str) -> str:
    s = s.lower().replace("&", "and").replace("st.", "state").replace("'", "")
    s = re.sub(r"\buniv(ersity)?\b|\bof\b|\bthe\b|\(.*?\)", " ", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def _sim(name: str, team: dict) -> float:
    n = _norm(name)
    best = 0.0
    for k in ("location", "shortDisplayName", "displayName", "nickname", "abbreviation"):
        v = team.get(k)
        if not v:
            continue
        v = _norm(v)
        best = max(best, 1.0 if n == v else SequenceMatcher(None, n, v).ratio())
    return best


def match_espn(event_ticker: str, team_names: list[str]) -> tuple[dict | None, float]:
    """Find the ESPN game for a Kalshi event by its date and the two team names."""
    d = ticker_date(event_ticker)
    if d is None or len(team_names) != 2:
        return None, 0.0
    a, b = team_names
    best, best_s = None, 0.0
    for day in (d, d - dt.timedelta(days=1), d + dt.timedelta(days=1)):
        for g in espn_day(day):
            s1 = min(_sim(a, g["home"]), _sim(b, g["away"]))
            s2 = min(_sim(a, g["away"]), _sim(b, g["home"]))
            s = max(s1, s2)
            if s > best_s:
                best, best_s = g, s
        if best_s >= 0.95:
            break
    return (best, best_s) if best_s >= 0.8 else (None, best_s)


# ---------------------------------------------------------------- candles
def candles(ticker: str, t0: dt.datetime, t1: dt.datetime) -> list[dict]:
    params = {"start_ts": int(t0.timestamp()), "end_ts": int(t1.timestamp()), "period_interval": 1}
    for url in (f"{K}/historical/markets/{ticker}/candlesticks",
                f"{K}/series/{SERIES}/markets/{ticker}/candlesticks"):
        try:
            j = fs._get(url, params, pause=0.15)
        except Exception:
            continue
        c = j.get("candlesticks") or []
        if c:
            return c
    return []


def _px(c: dict, side: str) -> float | None:
    q = c.get(side) or {}
    v = q.get("close_dollars", q.get("close"))
    try:
        v = float(v)
    except (TypeError, ValueError):
        return None
    return v if 0 < v < 1 else None


def backfill_month(month: str, data: Path, markets: list[dict]):
    now = dt.datetime.now(UTC)
    events = {e: ms for e, ms in by_event(markets).items()
              if (d := ticker_date(e)) and d.strftime("%Y-%m") == month}
    raw_root = "kalshi_backfill" if SERIES == "KXNCAAWBGAME" else f"kalshi_backfill_{SERIES}"
    raw_dir = data / "raw" / raw_root / month
    raw_dir.mkdir(parents=True, exist_ok=True)
    out_path = data / "odds" / SPORT / f"{month}.csv"
    kdir = data / "kalshi" / SERIES
    stats = {"events": len(events), "done_before": 0, "matched": 0, "unmatched": 0,
             "with_prices": 0, "rows": 0}
    rows, res_rows, unmatched = [], [], []
    for n, (ev, ms) in enumerate(sorted(events.items()), 1):
        raw_p = raw_dir / f"{ev}.json.gz"
        if raw_p.exists():
            stats["done_before"] += 1
            continue
        names = [m.get("yes_sub_title") or m.get("title", "") for m in ms]
        if not ESPN_PATH:
            # No ESPN schedule for this league: keep every candle up to market
            # close. Start time is unknown here, so the reader must cut at puck
            # drop from its own schedule. home/away = order in Kalshi's title.
            g = _no_espn_game(ev, ms)
            score = 0.0
        else:
            g, score = match_espn(ev, names)
        if g is None:
            stats["unmatched"] += 1
            unmatched.append({"event_ticker": ev, "teams": " | ".join(names),
                              "best_score": round(score, 3), "close_time": ms[0].get("close_time", "")})
            continue
        stats["matched"] += 1
        tip = pt(g["start"])  # for no-ESPN leagues this is market close, not the start
        home, away = g["home"].get("displayName", ""), g["away"].get("displayName", "")
        raw = {"event_ticker": ev, "espn_id": g["id"], "tip_off": g["start"], "match_score": score,
               "home": home, "away": away, "markets": {}}
        got_any = False
        for m in ms:
            name = m.get("yes_sub_title") or m.get("title", "")
            side_team = home if _sim(name, g["home"]) >= _sim(name, g["away"]) else away
            # Cap the window at 3 days before tip: a longer 1-minute range can be
            # refused by the live candlestick endpoint (seen on 2026-27 markets).
            t0 = max(pt(m["open_time"]) if m.get("open_time") else tip, tip - dt.timedelta(days=3))
            cs = candles(m["ticker"], t0, tip)
            raw["markets"][m["ticker"]] = {"team": side_team, "result": m.get("result"), "candles": cs}
            res_rows.append({"market_ticker": m["ticker"], "series": SERIES, "event_ticker": ev,
                             "outcome": side_team, "result": m.get("result", ""),
                             "close_time": m.get("close_time", ""), "settled_seen_at": iso(now),
                             "volume": m.get("volume_fp", m.get("volume", "")),
                             "last": m.get("last_price_dollars", m.get("last_price", ""))})
            last_ask = last_mid = None
            for c in cs:
                ts = dt.datetime.fromtimestamp(c["end_period_ts"], UTC)
                if ts > tip:
                    break
                ask, bid = _px(c, "yes_ask"), _px(c, "yes_bid")
                if ask is None or bid is None or ask - bid > MAX_SPREAD:
                    continue  # no real two-sided market yet (e.g. 0.02/0.98 at listing)
                base = {"sport_key": SPORT, "event_id": ev,
                        "commence_time": iso(tip) if ESPN_PATH else "",
                        "home_team": home, "away_team": away, "market": "h2h",
                        "outcome": side_team, "point": "", "book_last_update": iso(ts),
                        "captured_at": iso(now), "tier": "backfill" if ESPN_PATH else "backfill_to_close"}
                if ask and ask != last_ask:
                    rows.append(dict(base, bookmaker="kalshi", price=round(1 / ask, 4)))
                    last_ask = ask
                if ask and bid:
                    mid = (ask + bid) / 2
                    if mid != last_mid:
                        rows.append(dict(base, bookmaker="kalshi_mid", price=round(1 / mid, 4)))
                        last_mid = mid
                got_any = got_any or bool(ask)
        stats["with_prices"] += got_any
        with gzip.open(raw_p, "wt") as f:
            json.dump(raw, f)
        if n % 50 == 0:
            print(f"    {n}/{len(events)} events")
            flush(out_path, kdir, rows, res_rows, unmatched)
            stats["rows"] += len(rows)
            rows, res_rows, unmatched = [], [], []
    flush(out_path, kdir, rows, res_rows, unmatched)
    stats["rows"] += len(rows)
    return stats


def _no_espn_game(ev: str, ms: list[dict]) -> dict | None:
    close = max((m.get("close_time") or "" for m in ms), default="")
    if not close:
        return None
    title = ms[0].get("title", "")
    names = [m.get("yes_sub_title") or "" for m in ms]
    parts = re.split(r"\s+(?:vs\.?|at|@)\s+", re.sub(r"\s+(?:Winner|wins).*$", "", title), maxsplit=1)
    if len(parts) == 2:
        names = [parts[0].strip(), parts[1].strip()]
    names = (names + ["", ""])[:2]
    return {"id": "", "start": close, "home": {"displayName": names[0], "location": names[0]},
            "away": {"displayName": names[1], "location": names[1]}}


def flush(out_path, kdir, rows, res_rows, unmatched):
    fs._append(out_path, ODDS_FIELDS, rows)
    fs._append(kdir / "backfill_results.csv", fs.KALSHI_RESULT_FIELDS, res_rows)
    fs._append(kdir / "backfill_unmatched.csv", ["event_ticker", "teams", "best_score", "close_time"], unmatched)


def main():
    global SERIES, SPORT, ESPN_PATH
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", default=str(Path(__file__).resolve().parent / "data"))
    ap.add_argument("--month", help="YYYY-MM (by the game date in the ticker)")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--series", default=SERIES, help="Kalshi series ticker, e.g. KXSHLGAME")
    ap.add_argument("--sport", default=None, help="output folder under data/odds (default kalshi_<series>)")
    ap.add_argument("--espn", default=None, help="ESPN scoreboard path for start times; 'none' for leagues ESPN lacks")
    a = ap.parse_args()
    if a.series != SERIES:
        SERIES = a.series
        SPORT = a.sport or "kalshi_" + SERIES.lower().removeprefix("kx").removesuffix("game")
        ESPN_PATH = "" if (a.espn in (None, "none")) else a.espn
    elif a.espn:
        ESPN_PATH = "" if a.espn == "none" else a.espn
    markets = all_settled_markets()
    months = {}
    for e in by_event(markets):
        d = ticker_date(e)
        if d:
            months[d.strftime("%Y-%m")] = months.get(d.strftime("%Y-%m"), 0) + 1
    if a.list or not a.month:
        print(f"{len(markets)} settled markets, {sum(months.values())} games")
        for m in sorted(months):
            print(f"  {m}: {months[m]} games")
        print("MONTHS=" + " ".join(sorted(months)))
        return
    s = backfill_month(a.month, Path(a.data), markets)
    print(f"  {a.month}: {s}")


if __name__ == "__main__":
    main()
