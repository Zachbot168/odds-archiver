#!/usr/bin/env python3
"""Kalshi daily-high markets + NBM (NBS) forecasts from IEM. See PREREGISTRATION_WEATHER.md.
Output: data/pm/weather/{markets.csv.gz, candles.csv.gz, nbs_<station>.csv.gz}"""
import csv, gzip, io, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone, timedelta
from pathlib import Path
sys.path.insert(0, "pm")
import kalshi_survey as ks
OUT = Path("data/pm/weather"); OUT.mkdir(parents=True, exist_ok=True)
SER = {"KXHIGHNY": "KNYC", "KXHIGHCHI": "KMDW", "KXHIGHMIA": "KMIA", "KXHIGHAUS": "KAUS",
       "KXHIGHDEN": "KDEN", "KXHIGHLAX": "KLAX", "KXHIGHPHIL": "KPHL"}

def iem(station):
    p = OUT / f"nbs_{station}.csv.gz"
    if p.exists(): return
    rows, hdr = [], None
    d = datetime(2025, 11, 25, tzinfo=timezone.utc)
    while d < datetime(2026, 12, 2, tzinfo=timezone.utc):
        e = min(d + timedelta(days=15), datetime(2026, 12, 2, tzinfo=timezone.utc))
        u = (f"https://mesonet.agron.iastate.edu/cgi-bin/request/mos.py?station={station}&model=NBS"
             f"&sts={d:%Y-%m-%dT%H:%MZ}&ets={e:%Y-%m-%dT%H:%MZ}&format=csv")
        for a in range(6):
            try:
                with urllib.request.urlopen(urllib.request.Request(u, headers=ks.UA), timeout=120) as r:
                    txt = r.read().decode()
                break
            except Exception as ex:
                print("iem retry", station, d.date(), ex); time.sleep(20 * (a + 1)); txt = ""
        lines = txt.strip().splitlines()
        if lines:
            h = lines[0].split(","); hdr = hdr or h
            ix = [h.index(c) for c in ("runtime", "ftime", "txn", "tmp")]
            for ln in lines[1:]:
                f = ln.split(",")
                if len(f) == len(h) and f[ix[2]] != "": rows.append([f[i] for i in ix])
        print(station, d.date(), len(lines), flush=True)
        d = e; time.sleep(4)
    with gzip.open(p, "wt", newline="") as fh:
        w = csv.writer(fh); w.writerow(["runtime", "ftime", "txn", "tmp"]); w.writerows(rows)

def markets(series):
    ks.T0 = int(datetime(2025, 11, 30, tzinfo=timezone.utc).timestamp())
    ks.T1 = int(datetime(2026, 12, 2, 12, tzinfo=timezone.utc).timestamp())
    return ks.settled_markets(series, cap=10 ** 6)

def candles(m, series):
    ct = ks.ts(m["close_time"])
    p = {"start_ts": ct - 52 * 3600, "end_ts": ct, "period_interval": 60}
    urls = [f"{ks.K}/historical/markets/{m['ticker']}/candlesticks", f"{ks.K}/series/{series}/markets/{m['ticker']}/candlesticks"]
    if not m.get("_hist"): urls.reverse()
    for u in urls:
        c = ks.get(u, p).get("candlesticks")
        if c: return c
    return []

def main():
    mf = gzip.open(OUT / "markets.csv.gz", "wt", newline=""); mw = csv.writer(mf)
    mw.writerow(["series", "event_ticker", "ticker", "strike_type", "floor_strike", "cap_strike", "expiration_value", "result", "close_time", "volume", "src"])
    cf = gzip.open(OUT / "candles.csv.gz", "wt", newline=""); cw = csv.writer(cf)
    cw.writerow(["ticker", "end_ts", "yes_bid", "yes_ask", "price", "volume"])
    allm = []
    for s in SER:
        ms = markets(s); print(s, len(ms), "markets", flush=True)
        for m in ms:
            mw.writerow([s, m.get("event_ticker"), m["ticker"], m.get("strike_type"), m.get("floor_strike"), m.get("cap_strike"),
                         m.get("expiration_value"), m.get("result"), m.get("close_time"), m.get("volume_fp"), "hist" if m.get("_hist") else "live"])
            allm.append((m, s))
    mf.flush()
    def job(ms):
        m, s = ms
        out = []
        for x in candles(m, s):
            out.append([m["ticker"], x.get("end_period_ts"), ks._g(x.get("yes_bid"), "close"), ks._g(x.get("yes_ask"), "close"),
                        ks._g(x.get("price"), "close"), f"{(ks.f(x.get('volume_fp')) if x.get('volume_fp') is not None else ks.f(x.get('volume'))) or 0}"])
        return out
    with ThreadPoolExecutor(6) as ex:
        for i, rows in enumerate(ex.map(job, allm)):
            cw.writerows(rows)
            if i % 1000 == 0: print("candles", i, len(allm), ks.NCALL, flush=True)
    mf.close(); cf.close()

if __name__ == "__main__":
    if sys.argv[1] == "iem":
        for st in SER.values(): iem(st)
    else:
        main()
