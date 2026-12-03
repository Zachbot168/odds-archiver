#!/usr/bin/env python3
"""Odds archiver: records early and closing prices from The Odds API.

Designed to run every 30 minutes from a scheduler (GitHub Actions). Python
standard library only.

    export ODDS_API_KEY=...        # never saved to disk by this script
    python archiver.py             # one pass: free event lookups, then paid captures
    python archiver.py --dry-run   # free calls only, prints what it would buy
    python archiver.py --status    # summary of what is archived

Storage (all under --data, default ./data):
    raw/YYYY-MM-DD/<sport>__<UTC stamp>__<tier>.json.gz   exact API response
    odds/<sport>/YYYY-MM.csv     one row per price change (deduplicated)
    events/<sport>.csv           every game seen, with start time
    captures.csv                 one row per paid call (time, league, tier, credits)
    state.json                   which games already have early/close captures

Price-as-of rule for backtests: the price of (game, book, outcome) at time T
is the latest odds row with book_last_update <= T. Rows are only written when
a book's price actually changed, so an unchanged price is never duplicated;
captures.csv proves the archive looked at that moment.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import json
import os
import sys
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

BASE = "https://api.the-odds-api.com/v4"
HERE = Path(__file__).resolve().parent
UTC = dt.timezone.utc

ODDS_FIELDS = ["sport_key", "event_id", "commence_time", "home_team", "away_team",
               "bookmaker", "market", "outcome", "point", "price",
               "book_last_update", "captured_at", "tier"]
EVENT_FIELDS = ["event_id", "sport_key", "commence_time", "home_team", "away_team",
                "first_seen", "last_seen"]
CAPTURE_FIELDS = ["captured_at", "sport_key", "tier", "n_events", "n_rows_new",
                  "credits", "remaining_after"]


def now_utc() -> dt.datetime:
    return dt.datetime.now(UTC)


def iso(t: dt.datetime) -> str:
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_t(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


class Api:
    """Thin client. Tracks the remaining-credit header after every call."""

    def __init__(self, key: str):
        self.key = key
        self.remaining: int | None = None
        self.spent = 0

    def get(self, path: str, **params):
        params["apiKey"] = self.key
        url = f"{BASE}{path}?{urllib.parse.urlencode(params)}"
        for attempt in range(4):
            try:
                with urllib.request.urlopen(url, timeout=30) as r:
                    body = json.loads(r.read())
                    h = r.headers
                    if h.get("x-requests-remaining") is not None:
                        self.remaining = int(float(h["x-requests-remaining"]))
                    self.spent += int(float(h.get("x-requests-last") or 0))
                    return body, int(float(h.get("x-requests-last") or 0))
            except urllib.error.HTTPError as e:
                if e.code == 429 or e.code >= 500:
                    time.sleep(2 ** attempt * 2)
                    continue
                # Never echo the URL: it contains the key.
                raise RuntimeError(f"Odds API {path} -> HTTP {e.code}") from None
            except urllib.error.URLError:
                time.sleep(2 ** attempt * 2)
        raise RuntimeError(f"Odds API {path} failed after retries")


class Store:
    def __init__(self, root: Path):
        self.root = root
        root.mkdir(parents=True, exist_ok=True)
        self.state_path = root / "state.json"
        self.state = (json.loads(self.state_path.read_text())
                      if self.state_path.exists() else {"events": {}, "spend": {}, "early_done": {}})

    # ---- state -------------------------------------------------------
    def ev(self, event_id: str) -> dict:
        return self.state["events"].setdefault(event_id, {})

    def spent_today(self, day: str) -> int:
        return self.state["spend"].get(day, 0)

    def add_spend(self, day: str, n: int):
        self.state["spend"][day] = self.spent_today(day) + n

    def prune(self, now: dt.datetime):
        cutoff = now - dt.timedelta(days=3)
        ev = self.state["events"]
        for k in [k for k, v in ev.items() if v.get("commence") and parse_t(v["commence"]) < cutoff]:
            del ev[k]
        keep = {(now - dt.timedelta(days=i)).strftime("%Y-%m-%d") for i in range(40)}
        self.state["spend"] = {d: n for d, n in self.state["spend"].items() if d in keep}
        self.state["early_done"] = {k: d for k, d in self.state["early_done"].items() if d in keep}

    def save(self):
        tmp = self.state_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.state, indent=1, sort_keys=True))
        tmp.replace(self.state_path)

    # ---- files -------------------------------------------------------
    @staticmethod
    def _append(path: Path, fields: list[str], rows: list[dict]):
        if not rows:
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        new = not path.exists()
        with path.open("a", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            if new:
                w.writeheader()
            w.writerows(rows)

    def save_raw(self, sport: str, tier: str, stamp: dt.datetime, data):
        d = self.root / "raw" / stamp.strftime("%Y-%m-%d")
        d.mkdir(parents=True, exist_ok=True)
        p = d / f"{sport}__{stamp.strftime('%Y%m%dT%H%M%SZ')}__{tier}.json.gz"
        with gzip.open(p, "wt") as f:
            json.dump(data, f)

    def record_events(self, sport: str, events: list[dict], seen_at: dt.datetime):
        path = self.root / "events" / f"{sport}.csv"
        existing: dict[str, dict] = {}
        if path.exists():
            with path.open() as f:
                existing = {r["event_id"]: r for r in csv.DictReader(f)}
        changed = False
        for e in events:
            r = existing.get(e["id"])
            if r is None:
                existing[e["id"]] = {"event_id": e["id"], "sport_key": sport,
                                     "commence_time": e["commence_time"],
                                     "home_team": e.get("home_team", ""),
                                     "away_team": e.get("away_team", ""),
                                     "first_seen": iso(seen_at)}
                changed = True
            elif r["commence_time"] != e["commence_time"]:
                r["commence_time"] = e["commence_time"]  # rescheduled
                changed = True
        if changed:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=EVENT_FIELDS)
                w.writeheader()
                w.writerows(sorted(existing.values(), key=lambda r: (r["commence_time"], r["event_id"])))

    def record_odds(self, sport: str, tier: str, data: list[dict], captured: dt.datetime) -> int:
        """Append price rows that differ from the last stored price. Returns rows written."""
        last = self.state.setdefault("last_price", {})
        rows_by_month: dict[str, list[dict]] = {}
        for e in data:
            for b in e.get("bookmakers", []):
                for m in b.get("markets", []):
                    upd = m.get("last_update") or b.get("last_update") or ""
                    for o in m.get("outcomes", []):
                        point = o.get("point", "")
                        k = f"{e['id']}|{b['key']}|{m['key']}|{o['name']}|{point}"
                        sig = f"{o['price']}|{upd}"
                        if last.get(k) == sig:
                            continue
                        last[k] = sig
                        rows_by_month.setdefault(e["commence_time"][:7], []).append({
                            "sport_key": sport, "event_id": e["id"],
                            "commence_time": e["commence_time"],
                            "home_team": e.get("home_team", ""), "away_team": e.get("away_team", ""),
                            "bookmaker": b["key"], "market": m["key"], "outcome": o["name"],
                            "point": point, "price": o["price"], "book_last_update": upd,
                            "captured_at": iso(captured), "tier": tier})
        n = 0
        for month, rows in rows_by_month.items():
            self._append(self.root / "odds" / sport / f"{month}.csv", ODDS_FIELDS, rows)
            n += len(rows)
        return n

    def prune_last_price(self, live_ids: set[str]):
        lp = self.state.get("last_price", {})
        self.state["last_price"] = {k: v for k, v in lp.items() if k.split("|", 1)[0] in live_ids}

    def log_capture(self, row: dict):
        self._append(self.root / "captures.csv", CAPTURE_FIELDS, [row])


def days_until_reset(now: dt.datetime, reset_day: int) -> int:
    d = now.date()
    if d.day < reset_day:
        target = d.replace(day=min(reset_day, 28 if d.month == 2 else reset_day))
    else:
        y, m = (d.year + (d.month == 12), d.month % 12 + 1)
        target = dt.date(y, m, min(reset_day, 28 if m == 2 else reset_day))
    return max(1, (target - d).days)


def plan_league(sport: str, events: list[dict], store: Store, cfg: dict, now: dt.datetime):
    """Return the paid captures this league needs now: list of (tier, from, to, event_ids)."""
    sch = cfg["schedule"]
    today = now.strftime("%Y-%m-%d")
    future = [e for e in events if parse_t(e["commence_time"]) > now]
    for e in future:
        store.ev(e["id"])["commence"] = e["commence_time"]
    jobs = []

    close_until = now + dt.timedelta(minutes=sch["close_window_min"])
    closing = [e for e in future if parse_t(e["commence_time"]) <= close_until
               and not store.ev(e["id"]).get("close")]
    if closing:
        t0 = min(parse_t(e["commence_time"]) for e in closing)
        t1 = max(parse_t(e["commence_time"]) for e in closing)
        jobs.append(("close", t0, t1, [e["id"] for e in closing]))

    early_until = now + dt.timedelta(days=sch["early_days"])
    if now.hour >= sch["early_hour_utc"] and store.state["early_done"].get(sport) != today:
        # Games already being closed out this run gain nothing from an early capture.
        after = close_until if closing else now
        upcoming = [e for e in future if after < parse_t(e["commence_time"]) <= early_until]
        if upcoming:
            t0 = min(parse_t(e["commence_time"]) for e in upcoming)
            jobs.append(("early", t0, early_until, [e["id"] for e in upcoming]))
    return jobs


def run_free(args, cfg, store: Store):
    """Kalshi and ESPN: no key, no credits. Failures here never stop the paid part."""
    import free_sources as fs
    fcfg = cfg.get("free", {})
    now = now_utc()
    if args.dry_run:
        print("free sources: skipped in dry run")
        return
    try:
        for s, (live, new, res) in fs.kalshi_capture(fcfg.get("kalshi_series", []),
                                                     Path(args.data), store.state, now).items():
            print(f"  kalshi {s:<22} {live:>4} open markets, {new:>4} changed, {res:>3} new results")
    except Exception as e:  # keep going: the Odds API part is independent
        print(f"  kalshi FAILED: {e}")
    try:
        for s, n in fs.kalshi_orderbooks(fcfg.get("orderbook", {}), Path(args.data), now).items():
            print(f"  kalshi {s:<22} {n:>4} order books")
    except Exception as e:
        print(f"  kalshi order books FAILED: {e}")
    try:
        for name, n in fs.espn_capture(fcfg.get("espn", {}), Path(args.data), now).items():
            print(f"  espn   {name:<22} {n:>4} games (yesterday to tomorrow)")
    except Exception as e:
        print(f"  espn FAILED: {e}")
    store.save()


def run(args, cfg):
    store = Store(Path(args.data))
    run_free(args, cfg, store)
    key = (os.environ.get("ODDS_API_KEY") or "").strip()
    if not key:
        print("ODDS_API_KEY not set: skipping The Odds API (free sources only).")
        return
    api = Api(key)
    now = now_utc()
    today = now.strftime("%Y-%m-%d")
    markets = ",".join(cfg["api"]["markets"])
    books = cfg["api"]["bookmakers"]
    cost_per_call = len(cfg["api"]["markets"]) * ((len(books) + 9) // 10)

    # Free: which leagues are in season right now.
    sports, _ = api.get("/sports")
    active = {s["key"] for s in sports if s.get("active")}
    max_p = cfg["budget"].get("max_priority", 9)
    leagues = sorted((lg for lg in cfg["league"]
                      if lg.get("enabled", True) and lg.get("priority", 9) <= max_p),
                     key=lambda lg: lg.get("priority", 9))

    jobs = []
    live_ids: set[str] = set()
    for lg in leagues:
        sport = lg["key"]
        if sport not in active:
            continue
        events, _ = api.get(f"/sports/{sport}/events", dateFormat="iso")  # free
        store.record_events(sport, events, now)
        live_ids.update(e["id"] for e in events)
        for tier, t0, t1, ids in plan_league(sport, events, store, cfg, now):
            # Closing lines first: they cannot be recovered on the free tier.
            jobs.append((0 if tier == "close" else 1, lg.get("priority", 9), sport, tier, t0, t1, ids))
    jobs.sort(key=lambda j: (j[0], j[1]))

    remaining = api.remaining if api.remaining is not None else 0
    bud = cfg["budget"]
    pace = (remaining - bud["reserve"]) / days_until_reset(now, bud["reset_day"])
    allowance = int(pace) - store.spent_today(today)
    # Early captures follow strict pacing. Closing lines for priority-1
    # leagues may overdraw today's pace by up to 3 calls (the reserve still holds).
    if bud.get("daily_cap"):
        allowance = min(allowance, bud["daily_cap"] - store.spent_today(today))
    print(f"{now:%Y-%m-%d %H:%M}Z  remaining={remaining} reserve={bud['reserve']} "
          f"spent_today={store.spent_today(today)} allowance_today={allowance} "
          f"cost/call={cost_per_call} jobs={len(jobs)}")

    for _, prio, sport, tier, t0, t1, ids in jobs:
        label = f"  {tier:<5} p{prio} {sport:<36} {len(ids):>3} games"
        if args.dry_run:
            print(label + "  (dry run)")
            continue
        if remaining - cost_per_call < bud["reserve"]:
            print(label + "  SKIP: reserve")
            continue
        if allowance < cost_per_call and not (tier == "close" and prio == 1 and allowance > -cost_per_call * 3):
            print(label + "  SKIP: pacing")
            continue
        params = dict(bookmakers=",".join(books), markets=markets, oddsFormat="decimal",
                      dateFormat="iso",
                      commenceTimeFrom=iso(t0 - dt.timedelta(seconds=1)),
                      commenceTimeTo=iso(t1 + dt.timedelta(seconds=1)))
        cap_t = now_utc()
        data, cost = api.get(f"/sports/{sport}/odds", **params)
        remaining = api.remaining if api.remaining is not None else remaining - cost
        allowance -= cost
        store.add_spend(today, cost)
        store.save_raw(sport, tier, cap_t, data)
        n = store.record_odds(sport, tier, data, cap_t)
        got = {e["id"] for e in data}
        for eid in ids:
            if tier == "close":
                store.ev(eid)["close"] = iso(cap_t)
            else:
                store.ev(eid).setdefault("early", iso(cap_t))
        if tier == "early":
            store.state["early_done"][sport] = today
        store.log_capture({"captured_at": iso(cap_t), "sport_key": sport, "tier": tier,
                           "n_events": len(got), "n_rows_new": n, "credits": cost,
                           "remaining_after": remaining})
        print(label + f"  -> {len(got)} priced, {n} new rows, cost {cost}, left {remaining}")
        store.save()  # save after every paid call so a crash never re-buys it

    store.prune(now)
    store.prune_last_price(live_ids | {k for k in store.state["events"]})
    if not args.dry_run:
        store.save()


def status(args):
    root = Path(args.data)
    cap = root / "captures.csv"
    if not cap.exists():
        print("No captures yet.")
        return
    with cap.open() as f:
        rows = list(csv.DictReader(f))
    by = {}
    for r in rows:
        k = (r["sport_key"], r["tier"])
        n, c = by.get(k, (0, 0))
        by[k] = (n + 1, c + int(r["credits"]))
    print(f"{len(rows)} paid captures, {sum(int(r['credits']) for r in rows)} credits, "
          f"last remaining {rows[-1]['remaining_after']}")
    for (s, t), (n, c) in sorted(by.items()):
        print(f"  {s:<36} {t:<5} {n:>4} captures {c:>5} credits")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default=str(HERE / "config.toml"))
    ap.add_argument("--data", default=str(HERE / "data"))
    ap.add_argument("--dry-run", action="store_true", help="free calls only")
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    if a.status:
        return status(a)
    cfg = tomllib.loads(Path(a.config).read_text())
    try:
        run(a, cfg)
    except RuntimeError as e:
        # Free-source data is already saved; let the workflow still commit it,
        # but make the problem visible in the log.
        print(f"::error::{e}")
        if "HTTP 401" in str(e):
            print("::error::The Odds API rejected the key. Check the ODDS_API_KEY secret.")


if __name__ == "__main__":
    main()
