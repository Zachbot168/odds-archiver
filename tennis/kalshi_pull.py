#!/usr/bin/env python3
"""Kalshi hourly price history for settled tennis match markets (thread "Test low-tier tennis value bets").

    python tennis/kalshi_pull.py KXITFMATCH [--since 2026-01-01] [--hours 72]

For every settled event in the series it takes ONE market (the first ticker
alphabetically; the other player is bought as NO at 1 - yes_bid) and pulls
hourly candlesticks from max(open, close - hours) to close.

Writes (resumable, one file per close month):
  data/tennis/kalshi/<series>/markets_<YYYY-MM>.csv   one row per event: tickers, title, rules, times, result
  data/tennis/kalshi/<series>/candles_<YYYY-MM>.csv.gz  ticker,end_ts,yes_bid,yes_ask,last,volume,oi
Public endpoints only, no key.
"""
from __future__ import annotations
import argparse, csv, gzip, json, sys, time, urllib.error, urllib.parse, urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

K = "https://api.elections.kalshi.com/trade-api/v2"
UA = {"User-Agent": "odds-archiver/1.0 (personal research)", "Accept": "application/json"}
MFIELDS = ["event_ticker", "ticker", "other_ticker", "title", "result", "open_time", "close_time",
           "expected_expiration_time", "volume", "hist", "rules_primary"]
CFIELDS = ["ticker", "end_ts", "yes_bid", "yes_ask", "last", "volume", "oi"]


def get(url, p=None, pause=0.08):
    q = url + ("?" + urllib.parse.urlencode(p) if p else "")
    for a in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(q, headers=UA), timeout=60) as r:
                b = json.loads(r.read())
            time.sleep(pause)
            return b
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                time.sleep(2 * 2 ** a); continue
            return {}
        except Exception:  # noqa: BLE001
            time.sleep(2 * 2 ** a)
    return {}


def ts(s):
    return int(datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()) if s else None


def f(v):
    try: return float(v)
    except (TypeError, ValueError): return None


def g(d, k):
    d = d or {}
    v = d.get(k + "_dollars")
    return f(v if v is not None else d.get(k))


def settled(series, since):
    out = []
    for base in (f"{K}/markets", f"{K}/historical/markets"):
        cur = None
        while True:
            p = {"series_ticker": series, "limit": 1000, "min_close_ts": since}
            if "historical" not in base: p["status"] = "settled"
            if cur: p["cursor"] = cur
            j = get(base, p)
            ms = j.get("markets", [])
            for m in ms:
                if m.get("result") in ("yes", "no"):
                    m["_hist"] = "historical" in base; out.append(m)
            cur = j.get("cursor")
            if not cur or not ms: break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("series"); ap.add_argument("--since", default="2026-01-01"); ap.add_argument("--hours", type=int, default=72)
    ap.add_argument("--budget-min", type=float, default=320)
    a = ap.parse_args()
    t_start = time.time()
    since = int(datetime.fromisoformat(a.since).replace(tzinfo=timezone.utc).timestamp())
    out = Path("data/tennis/kalshi") / a.series; out.mkdir(parents=True, exist_ok=True)
    ms = settled(a.series, since)
    ev = defaultdict(list)
    for m in ms: ev[m["event_ticker"]].append(m)
    print(a.series, "settled markets", len(ms), "events", len(ev))
    done = set()
    for p in out.glob("markets_*.csv"):
        with open(p) as fh: done |= {r["event_ticker"] for r in csv.DictReader(fh)}
    todo = sorted((e for e in ev if e not in done), key=lambda e: ev[e][0]["close_time"])
    print("to do", len(todo))
    n = 0
    for e in todo:
        if (time.time() - t_start) / 60 > a.budget_min: print("time budget reached"); break
        mm = sorted(ev[e], key=lambda m: m["ticker"]); m = mm[0]
        ct = ts(m["close_time"]); ot = ts(m.get("open_time")) or ct - a.hours * 3600
        p = {"start_ts": max(ot, ct - a.hours * 3600), "end_ts": ct, "period_interval": 60}
        urls = [f"{K}/series/{a.series}/markets/{m['ticker']}/candlesticks", f"{K}/historical/markets/{m['ticker']}/candlesticks"]
        if m["_hist"]: urls.reverse()
        c = []
        for u in urls:
            c = get(u, p).get("candlesticks") or []
            if c: break
        month = m["close_time"][:7]
        rows = [{"ticker": m["ticker"], "end_ts": x.get("end_period_ts"), "yes_bid": g(x.get("yes_bid"), "close"),
                 "yes_ask": g(x.get("yes_ask"), "close"), "last": g(x.get("price"), "close"),
                 "volume": f(x.get("volume_fp")) if x.get("volume_fp") is not None else f(x.get("volume")),
                 "oi": f(x.get("open_interest_fp")) if x.get("open_interest_fp") is not None else f(x.get("open_interest"))}
                for x in c]
        cp = out / f"candles_{month}.csv.gz"; new = not cp.exists()
        with gzip.open(cp, "at", newline="") as fh:
            w = csv.DictWriter(fh, CFIELDS)
            if new: w.writeheader()
            w.writerows(rows)
        mp = out / f"markets_{month}.csv"; new = not mp.exists()
        with open(mp, "a", newline="") as fh:
            w = csv.DictWriter(fh, MFIELDS)
            if new: w.writeheader()
            w.writerow({"event_ticker": e, "ticker": m["ticker"], "other_ticker": mm[1]["ticker"] if len(mm) > 1 else "",
                        "title": m.get("title"), "result": m.get("result"), "open_time": m.get("open_time"),
                        "close_time": m.get("close_time"), "expected_expiration_time": m.get("expected_expiration_time"),
                        "volume": m.get("volume_fp") or m.get("volume"), "hist": int(m["_hist"]),
                        "rules_primary": (m.get("rules_primary") or "")[:300]})
        n += 1
        if n % 1000 == 0: print(" ", n, round((time.time() - t_start) / 60, 1), "min")
    print("events written", n, "remaining", len(todo) - n)


if __name__ == "__main__":
    main()
