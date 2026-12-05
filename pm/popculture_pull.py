#!/usr/bin/env python3
"""Recurring pop-culture Kalshi markets (thread "Find soft niche prediction markets", follow-up 2026-12-04).
Step 1 (list): every settled market Dec 2025-Nov 2026 in Entertainment/Culture/Social series that are
daily/weekly/monthly/custom. Step 2 (candles): checkpoints 72h, 24h, 6h before close for up to 150 events per
series and up to 12 traded markets per event, in series with >= 15 settled events.
Output data/pm/popculture/."""
import csv, gzip, random, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, "pm")
import kalshi_survey as ks
OUT = Path("data/pm/popculture"); OUT.mkdir(parents=True, exist_ok=True)
CATS = {"Entertainment", "Culture", "Social"}
FREQ = {"daily", "weekly", "monthly", "custom"}

def do_series(s):
    tk = s["ticker"]
    ms = ks.settled_markets(tk, cap=10 ** 6)
    rows = [ks.mrow(m, tk, s.get("category")) + [m.get("rules_primary", "")[:300].replace("\n", " "), "hist" if m.get("_hist") else "live",
            m.get("expiration_value")] for m in ms]
    cps = []
    ev = {}
    for m in ms:
        if (ks.f(m.get("volume_fp")) or 0) > 0: ev.setdefault(m["event_ticker"], []).append(m)
    if len({m["event_ticker"] for m in ms}) >= 15:
        rng = random.Random(f"pop-{tk}")
        evs = sorted(ev); rng.shuffle(evs)
        for e in evs[:150]:
            mm = sorted(ev[e], key=lambda m: -(ks.f(m.get("volume_fp")) or 0))[:12]
            for m in mm:
                ct = ks.ts(m["close_time"])
                p = {"start_ts": ct - 75 * 3600, "end_ts": ct, "period_interval": 60}
                urls = [f"{ks.K}/historical/markets/{m['ticker']}/candlesticks", f"{ks.K}/series/{tk}/markets/{m['ticker']}/candlesticks"]
                if not m.get("_hist"): urls.reverse()
                c = []
                for u in urls:
                    c = ks.get(u, p).get("candlesticks") or []
                    if c: break
                for name, h in (("C72", 72), ("A24", 24), ("B6", 6)):
                    r = ks.pick(c, ct - h * 3600) if c else None
                    cps.append([tk, s.get("category"), e, m["ticker"], m["close_time"], m["result"], s.get("fee_multiplier"),
                                ks.f(m.get("volume_fp")), name] + (list(r) if r else [None] * 5))
    return rows, cps

def main():
    series = [s for s in ks.all_series() if s.get("category") in CATS and s.get("frequency") in FREQ]
    print("series:", len(series), flush=True)
    lf = gzip.open(OUT / "settled_markets.csv.gz", "wt", newline=""); lw = csv.writer(lf)
    lw.writerow(ks.MKT + ["rules", "src", "expiration_value"])
    cf = gzip.open(OUT / "checkpoints.csv.gz", "wt", newline=""); cw = csv.writer(cf)
    cw.writerow(["series", "category", "event_ticker", "ticker", "close_time", "result", "fee_multiplier", "volume", "cp",
                 "yes_bid", "yes_ask", "last", "vol24_usd", "lag_s"])
    t0 = time.time()
    with ThreadPoolExecutor(6) as ex:
        for i, (rows, cps) in enumerate(ex.map(do_series, series)):
            lw.writerows(rows); cw.writerows(cps)
            if i % 50 == 0: print(i, len(series), ks.NCALL, f"{time.time()-t0:.0f}s", flush=True); lf.flush(); cf.flush()
    lf.close(); cf.close(); print("done", ks.NCALL)

if __name__ == "__main__":
    ks.T0 = 1764547200  # 2025-12-01
    ks.T1 = 1796083200  # 2026-12-01
    main()
