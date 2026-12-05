#!/usr/bin/env python3
"""Live paper trading: Pinnacle-anchored value bets on SHL and Liiga hockey.

Rules: paper/RULES-HOCKEY-VALUE-2026-12-03.md (fixed before the first live bet).
Backtest behind it: algobet-claude ncaam-model/FINDINGS.md, Test B.

Runs after the archiver in the archive-odds workflow (every 30 min):

  1. Free /events call per league. For each game, the checks are 6 h, 2 h and 30 min
     before start (a check counts if a run lands within 45 min after its time).
  2. If a check is due, take one /odds snapshot of the league (1 credit), unless the
     archiver saved a snapshot of that league in the last 20 minutes (then reuse it).
  3. Fair price = Pinnacle 2-way price with the margin removed (multiplicative).
     A paper bet is logged the FIRST time a venue's price on either side gives
     edge = price x fair - 1 >= 2%. One bet per game per venue.
  4. Grading: closing price = the latest Pinnacle price seen before start (our own
     30-min snapshot, or a later archiver capture). Results from Kalshi settlements.

    python paper/hockey_value.py run       # needs ODDS_API_KEY
    python paper/hockey_value.py report    # rebuild REPORT.md only (no key, no credits)
"""
from __future__ import annotations

import csv
import datetime as dt
import difflib
import glob
import gzip
import json
import math
import os
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from archiver import Api, iso, now_utc, parse_t  # noqa: E402

OUT = ROOT / "paper" / "hockey"
DATA = ROOT / "data"
LEAGUES = {"icehockey_sweden_hockey_league": "KXSHLGAME", "icehockey_liiga": "KXLIIGAGAME"}
CHECKS_H = [6, 2, 0.5]
TOL_H = 0.75
THRESHOLD = 0.02
PRIMARY = {"draftkings", "betrivers"}          # the venues the backtest passed on
BOOKS = ["pinnacle", "draftkings", "fanduel", "betmgm", "espnbet", "betrivers",
         "hardrockbet", "kalshi", "novig", "prophetx"]   # 10 books = 1 credit
KALSHI_TAKER = 0.07
RESERVE = 80          # never spend the shared key below this many credits
DAILY_MAX = 12        # this script's own cap per UTC day
SNAP_FIELDS = ["captured_at", "sport_key", "event_id", "commence_time", "home_team", "away_team",
               "check_h", "bookmaker", "side", "price", "eff_price", "book_last_update", "source"]
BET_FIELDS = ["bet_id", "placed_at", "check_h", "sport_key", "event_id", "commence_time",
              "home_team", "away_team", "venue", "primary", "side", "team", "price", "eff_price",
              "fair_p", "edge", "venue_last_update", "pinnacle_last_update"]


# ---------- small helpers

def load_json(p: Path, default):
    try:
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return default


def append_csv(p: Path, fields, rows):
    if not rows:
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    new = not p.exists()
    with p.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        if new:
            w.writeheader()
        w.writerows(rows)


def read_csv(p: Path):
    if not p.exists():
        return []
    with p.open(newline="") as f:
        return list(csv.DictReader(f))


def eff_price(book: str, price: float) -> float:
    """Decimal odds after the venue's fee. Kalshi taker fee 0.07 P (1-P) per contract."""
    if book == "kalshi":
        p = 1 / price
        return 1 / (p + KALSHI_TAKER * p * (1 - p))
    return price


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    drop = {"hc", "if", "ik", "bk", "aik", "sk", "hockey", "club", "lakers"}
    return " ".join(w for w in s.split() if w not in drop) or s


def sim(a: str, b: str) -> float:
    a, b = norm(a), norm(b)
    ta, tb = set(a.split()), set(b.split())
    if ta and tb and (ta <= tb or tb <= ta):
        return 1.0
    return difflib.SequenceMatcher(None, a, b).ratio()


# ---------- snapshots

def two_way(ev: dict):
    """{book: {"H": (price, last_update), "A": (...)}} for a 2-way h2h market."""
    out = {}
    for b in ev.get("bookmakers") or []:
        for m in b.get("markets") or []:
            if m.get("key") != "h2h":
                continue
            oc = {o["name"]: o["price"] for o in m.get("outcomes") or []}
            if len(oc) != 2 or ev["home_team"] not in oc or ev["away_team"] not in oc:
                continue
            upd = m.get("last_update") or b.get("last_update") or ""
            out[b["key"]] = {"H": (float(oc[ev["home_team"]]), upd), "A": (float(oc[ev["away_team"]]), upd)}
    return out


def recent_archiver_snapshot(sport: str, now: dt.datetime, ids: set[str]):
    """Reuse an archiver /odds capture of this league from the last 20 minutes."""
    best = None
    for day in {now.strftime("%Y-%m-%d"), (now - dt.timedelta(hours=1)).strftime("%Y-%m-%d")}:
        for f in glob.glob(str(DATA / "raw" / day / f"{sport}__*.json.gz")):
            stamp = dt.datetime.strptime(Path(f).name.split("__")[1], "%Y%m%dT%H%M%SZ").replace(tzinfo=dt.timezone.utc)
            if 0 <= (now - stamp).total_seconds() <= 1200 and (best is None or stamp > best[0]):
                best = (stamp, f)
    if not best:
        return None
    data = json.load(gzip.open(best[1], "rt"))
    if not ids <= {e["id"] for e in data}:
        return None
    return best[0], data


def due_checks(events, state, now):
    due = {}
    for e in events:
        st = parse_t(e["commence_time"])
        if st <= now:
            continue
        c = state["checks"].setdefault(e["id"], {"start": e["commence_time"], "done": []})
        done = c["done"]
        for h in CHECKS_H:
            t = st - dt.timedelta(hours=h)
            if t <= now < t + dt.timedelta(hours=TOL_H) and h not in done:
                due[e["id"]] = h
    return due


def run(state):
    key = (os.environ.get("ODDS_API_KEY") or "").strip()
    if not key:
        print("hockey_value: ODDS_API_KEY not set, skipping live checks")
        return
    api = Api(key)
    now = now_utc()
    today = now.strftime("%Y-%m-%d")
    spent = state["spent"].get(today, 0)
    snaps, bets = [], []
    placed = {b["bet_id"] for b in read_csv(OUT / "bets.csv")}
    for sport in LEAGUES:
        events, _ = api.get(f"/sports/{sport}/events", dateFormat="iso")   # free
        due = due_checks(events, state, now)
        if not due:
            continue
        snap = recent_archiver_snapshot(sport, now, set(due))
        source = "archiver"
        if snap is None:
            rem = api.remaining if api.remaining is not None else 0
            if rem - 1 < RESERVE or spent >= DAILY_MAX:
                print(f"hockey_value: {sport} {len(due)} checks due, SKIP (credits left {rem}, spent today {spent})")
                continue
            starts = [parse_t(e["commence_time"]) for e in events if e["id"] in due]
            data, cost = api.get(f"/sports/{sport}/odds", bookmakers=",".join(BOOKS), markets="h2h",
                                 oddsFormat="decimal", dateFormat="iso",
                                 commenceTimeFrom=iso(min(starts) - dt.timedelta(seconds=1)),
                                 commenceTimeTo=iso(max(starts) + dt.timedelta(seconds=1)))
            spent += cost
            state["spent"][today] = spent
            snap, source = (now, data), "own"
        cap_t, data = snap
        for ev in data:
            if ev["id"] not in due:
                continue
            h = due[ev["id"]]
            c = state["checks"][ev["id"]]
            c["done"] = sorted(set(c["done"]) | {x for x in CHECKS_H if x >= h})
            books = two_way(ev)
            for bk, sides in books.items():
                for side, (price, upd) in sides.items():
                    snaps.append({"captured_at": iso(cap_t), "sport_key": sport, "event_id": ev["id"],
                                  "commence_time": ev["commence_time"], "home_team": ev["home_team"],
                                  "away_team": ev["away_team"], "check_h": h, "bookmaker": bk, "side": side,
                                  "price": price, "eff_price": round(eff_price(bk, price), 4),
                                  "book_last_update": upd, "source": source})
            pin = books.get("pinnacle")
            if not pin:
                continue
            ih, ia = 1 / pin["H"][0], 1 / pin["A"][0]
            fair = {"H": ih / (ih + ia), "A": ia / (ih + ia)}
            for bk, sides in books.items():
                if bk == "pinnacle" or f"{ev['id']}|{bk}" in placed:
                    continue
                best = max(((eff_price(bk, p) * fair[s] - 1, s, p, u) for s, (p, u) in sides.items()))
                edge, s, p, u = best
                if edge < THRESHOLD:
                    continue
                bid = f"{ev['id']}|{bk}"
                placed.add(bid)
                bets.append({"bet_id": bid, "placed_at": iso(cap_t), "check_h": h, "sport_key": sport,
                             "event_id": ev["id"], "commence_time": ev["commence_time"],
                             "home_team": ev["home_team"], "away_team": ev["away_team"], "venue": bk,
                             "primary": int(bk in PRIMARY), "side": s,
                             "team": ev["home_team"] if s == "H" else ev["away_team"], "price": p,
                             "eff_price": round(eff_price(bk, p), 4), "fair_p": round(fair[s], 4),
                             "edge": round(edge, 4), "venue_last_update": u,
                             "pinnacle_last_update": pin[s][1]})
        print(f"hockey_value: {sport} checks {sorted(set(due.values()))} on {len(due)} games ({source}), "
              f"new bets so far {len(bets)}")
    append_csv(OUT / "snapshots.csv", SNAP_FIELDS, snaps)
    append_csv(OUT / "bets.csv", BET_FIELDS, bets)
    # forget finished games after 3 days
    cut = iso(now - dt.timedelta(days=3))
    state["spent"] = {d: n for d, n in state["spent"].items() if d >= (now - dt.timedelta(days=7)).strftime("%Y-%m-%d")}
    state["checks"] = {k: v for k, v in state["checks"].items() if v["start"] >= cut}


# ---------- grading and report

_ARCH = None


def archive_pinnacle():
    """Archiver Pinnacle h2h rows for these leagues, by event id (read once)."""
    global _ARCH
    if _ARCH is None:
        _ARCH = {}
        for sport in LEAGUES:
            for f in sorted(glob.glob(str(DATA / "odds" / sport / "*.csv")))[-3:]:
                for r in read_csv(Path(f)):
                    if r["bookmaker"] == "pinnacle" and r["market"] == "h2h":
                        _ARCH.setdefault(r["event_id"], []).append(r)
    return _ARCH


def pinnacle_close(event_id: str, start: str, snaps):
    """Latest Pinnacle 2-way price before start from our snapshots and the archiver's rows."""
    pts = []
    for r in snaps:
        if r["event_id"] == event_id and r["bookmaker"] == "pinnacle" and r["captured_at"] < start:
            pts.append((r["captured_at"], r["side"], float(r["price"])))
    for r in archive_pinnacle().get(event_id, []):
        if r["captured_at"] < start:
            side = "H" if r["outcome"] == r["home_team"] else "A" if r["outcome"] == r["away_team"] else None
            if side:
                pts.append((r["captured_at"], side, float(r["price"])))
    last = {}
    for t, s, p in sorted(pts):
        last[s] = (t, p)
    if "H" not in last or "A" not in last:
        return None, None
    ih, ia = 1 / last["H"][1], 1 / last["A"][1]
    return ih / (ih + ia), max(last["H"][0], last["A"][0])


def kalshi_results():
    """[(date, winner, loser)] from the archiver's Kalshi settlements."""
    out = []
    for series in LEAGUES.values():
        rows = read_csv(DATA / "kalshi" / series / "results.csv") + read_csv(DATA / "kalshi" / series / "backfill_results.csv")
        by_ev = {}
        for r in rows:
            by_ev.setdefault(r["event_ticker"], []).append(r)
        for ev, rs in by_ev.items():
            win = [r["outcome"] for r in rs if r["result"] == "yes"]
            lose = [r["outcome"] for r in rs if r["result"] == "no"]
            if len(win) == 1 and len(lose) == 1:
                out.append(((rs[0].get("close_time") or "")[:10], win[0], lose[0]))
    return out


def result_for(b, results):
    st = parse_t(b["commence_time"])
    days = {(st + dt.timedelta(days=d)).strftime("%Y-%m-%d") for d in (0, 1)}
    best, score = None, 0.0
    for day, w, l in results:
        if day not in days:
            continue
        s_hw = sim(b["home_team"], w) + sim(b["away_team"], l)
        s_aw = sim(b["away_team"], w) + sim(b["home_team"], l)
        if max(s_hw, s_aw) > score:
            score, best = max(s_hw, s_aw), ("H" if s_hw >= s_aw else "A")
    if score < 1.5:
        return None
    return 1.0 if best == b["side"] else 0.0


def stats(rows, col):
    xs = [r[col] for r in rows if r.get(col) is not None]
    n = len(xs)
    if n < 2:
        return n, (xs[0] if xs else float("nan")), float("nan")
    m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))
    return n, m, (m / (sd / math.sqrt(n)) if sd > 0 else float("nan"))


def report():
    bets = read_csv(OUT / "bets.csv")
    snaps = read_csv(OUT / "snapshots.csv")
    results = kalshi_results()
    now = now_utc()
    graded = []
    for b in bets:
        r = dict(b)
        eff = float(b["eff_price"])
        r["clv"] = r["roi"] = None
        if parse_t(b["commence_time"]) < now:
            pc, t = pinnacle_close(b["event_id"], b["commence_time"], snaps)
            if pc is not None and t > b["placed_at"]:      # a later Pinnacle price exists
                p = pc if b["side"] == "H" else 1 - pc
                r["clv"] = eff * p - 1
            won = result_for(b, results)
            if won is not None:
                r["roi"] = won * eff - 1
        graded.append(r)
    with (OUT / "graded.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(graded[0]) if graded else BET_FIELDS + ["clv", "roi"])
        w.writeheader()
        w.writerows(graded)

    def line(label, rows):
        n, e, _ = stats([{"e": float(r["edge"])} for r in rows], "e")
        nc, c, ct = stats(rows, "clv")
        nr, ro, rt = stats(rows, "roi")
        f = lambda x: "-" if x != x else f"{x:+.1%}"  # noqa: E731
        g = lambda x: "-" if x != x else f"{x:.1f}"  # noqa: E731
        return f"| {label} | {len(rows)} | {f(e)} | {nc} | {f(c)} | {g(ct)} | {nr} | {f(ro)} | {g(rt)} |"

    prim = [r for r in graded if r["primary"] == "1"]
    lines = [
        "# Hockey value paper trading (SHL, Liiga)", "",
        f"Updated {iso(now)}. Rules: paper/RULES-HOCKEY-VALUE-2026-12-03.md. Paper only, no money.", "",
        "Bet when a venue beats Pinnacle's no-vig price by 2% or more at the 6 h, 2 h or 30 min check. "
        "CLV is against the latest Pinnacle price we saw before start; ROI uses Kalshi settlements.", "",
        "| Group | Bets | Mean edge | CLV graded | Mean CLV | CLV t | Settled | ROI | ROI t |",
        "|---|---|---|---|---|---|---|---|---|",
        line("**Primary: DraftKings + BetRivers**", prim),
        line("All venues", graded),
    ]
    for v in sorted({r["venue"] for r in graded}):
        lines.append(line(v, [r for r in graded if r["venue"] == v]))
    for h in CHECKS_H:
        lines.append(line(f"first trigger at {h} h", [r for r in graded if float(r["check_h"]) == h]))
    np_ = sum(1 for r in prim if r["roi"] is not None)
    lines += ["", f"Verdict at 150 settled primary bets (now {np_}): pass needs mean CLV > 0 with t > 2 "
              "and ROI > 0, same as the backtest.", "",
              "Recent bets:", "", "| Placed | Game | Venue | Team | Price | Edge | Check |", "|---|---|---|---|---|---|---|"]
    for b in sorted(bets, key=lambda b: b["placed_at"], reverse=True)[:20]:
        lines.append(f"| {b['placed_at'][:16]} | {b['home_team']} v {b['away_team']} | {b['venue']} | "
                     f"{b['team']} | {b['price']} | {float(b['edge']):+.1%} | {b['check_h']} h |")
    (OUT / "REPORT.md").write_text("\n".join(lines) + "\n")
    print(f"hockey_value: report {len(bets)} bets, {np_} primary settled")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    OUT.mkdir(parents=True, exist_ok=True)
    state = load_json(OUT / "state.json", {})
    state.setdefault("checks", {})
    state.setdefault("spent", {})
    if cmd == "run":
        run(state)
        (OUT / "state.json").write_text(json.dumps(state, indent=1, sort_keys=True))
    report()


if __name__ == "__main__":
    main()
