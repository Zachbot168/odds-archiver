#!/usr/bin/env python3
"""Kalshi prediction-market survey (thread "Find soft niche prediction markets").

    python pm/kalshi_survey.py open      # every open market: category, spread, volume, OI
    python pm/kalshi_survey.py settled   # settled-market list + checkpoint candles (see PREREGISTRATION.md)

Public endpoints only, no key. Output under data/pm/kalshi/.
"""
from __future__ import annotations
import csv, gzip, json, random, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

K = "https://api.elections.kalshi.com/trade-api/v2"
UA = {"User-Agent": "odds-archiver/1.0 (personal research)", "Accept": "application/json"}
OUT = Path("data/pm/kalshi"); OUT.mkdir(parents=True, exist_ok=True)
T0 = int(datetime(2025, 12, 1, tzinfo=timezone.utc).timestamp())
T1 = int(datetime(2026, 12, 1, tzinfo=timezone.utc).timestamp())
NCALL = 0


def get(url, p=None, pause=0.25):
    global NCALL
    q = url + ("?" + urllib.parse.urlencode(p) if p else "")
    for a in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(q, headers=UA), timeout=40) as r:
                b = json.loads(r.read())
            NCALL += 1
            time.sleep(pause)
            return b
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                time.sleep(2 * 2 ** a); continue
            if e.code == 404:
                return {}
            raise
        except Exception:
            time.sleep(2 * 2 ** a)
    return {}


def f(v):
    try: return float(v)
    except (TypeError, ValueError): return None


def ts(s):
    return int(datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()) if s else None


def all_series():
    out, cur = [], None
    while True:
        p = {"limit": 1000}
        if cur: p["cursor"] = cur
        j = get(f"{K}/series", p)
        out += j.get("series", [])
        cur = j.get("cursor")
        if not cur or not j.get("series"): break
    if len(out) < 50:  # endpoint may ignore limit/cursor
        out = get(f"{K}/series").get("series", out)
    return out


def save_series(series):
    with gzip.open(OUT / "series.csv.gz", "wt", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["series", "category", "tags", "frequency", "fee_type", "fee_multiplier", "title"])
        for s in series:
            w.writerow([s.get("ticker"), s.get("category"), "|".join(s.get("tags") or []), s.get("frequency"),
                        s.get("fee_type"), s.get("fee_multiplier"), (s.get("title") or "")[:120]])


MKT = ["series", "category", "event_ticker", "ticker", "title", "status", "result", "open_time", "close_time",
       "yes_bid", "yes_ask", "yes_bid_size", "yes_ask_size", "last", "volume", "volume_24h", "open_interest",
       "liquidity"]


def mrow(m, series, cat):
    return [series, cat, m.get("event_ticker"), m.get("ticker"), (m.get("title") or "")[:140], m.get("status"),
            m.get("result"), m.get("open_time"), m.get("close_time"), f(m.get("yes_bid_dollars")),
            f(m.get("yes_ask_dollars")), f(m.get("yes_bid_size_fp")), f(m.get("yes_ask_size_fp")),
            f(m.get("last_price_dollars")), f(m.get("volume_fp")), f(m.get("volume_24h_fp")),
            f(m.get("open_interest_fp")), f(m.get("liquidity_dollars"))]


def cmd_open():
    series = all_series(); save_series(series)
    cat = {s["ticker"]: s.get("category") for s in series}
    print("series:", len(series))
    n, cur = 0, None
    with gzip.open(OUT / "open_markets.csv.gz", "wt", newline="") as fh:
        w = csv.writer(fh); w.writerow(MKT)
        while True:
            p = {"status": "open", "limit": 200, "with_nested_markets": "true"}
            if cur: p["cursor"] = cur
            j = get(f"{K}/events", p)
            for e in j.get("events", []):
                st = e.get("series_ticker") or ""
                if st.startswith("KXMVE"): continue
                for m in e.get("markets", []):
                    w.writerow(mrow(m, st, cat.get(st) or e.get("category"))); n += 1
            cur = j.get("cursor")
            if not cur or not j.get("events"): break
    print("open markets:", n, "calls:", NCALL)


def settled_markets(series_ticker, cap=3000):
    out = []
    for base in (f"{K}/markets", f"{K}/historical/markets"):
        cur, got = None, 0
        while got < cap:
            p = {"series_ticker": series_ticker, "limit": 1000, "min_close_ts": T0, "max_close_ts": T1}
            if base.endswith("/markets") and "historical" not in base: p["status"] = "settled"
            if cur: p["cursor"] = cur
            j = get(base, p)
            ms = j.get("markets", [])
            for m in ms:
                ct = ts(m.get("close_time"))
                if m.get("result") in ("yes", "no") and ct and T0 <= ct < T1:
                    m["_hist"] = "historical" in base; out.append(m)
            got += len(ms)
            cur = j.get("cursor")
            if not cur or not ms: break
    return out


def candles(m, series_ticker):
    ct = ts(m["close_time"]); st = ct - 26 * 3600
    p = {"start_ts": st, "end_ts": ct, "period_interval": 60}
    urls = [f"{K}/historical/markets/{m['ticker']}/candlesticks", f"{K}/series/{series_ticker}/markets/{m['ticker']}/candlesticks"]
    if not m.get("_hist"): urls.reverse()
    for u in urls:
        j = get(u, p)
        c = j.get("candlesticks")
        if c: return c
    return []


def _g(dct, k):
    dct = dct or {}
    v = dct.get(k + "_dollars")
    return f(v if v is not None else dct.get(k))


def pick(c, t):
    """Last hourly candle ending at or before t, plus $ volume in the 24h before t.
    Live and /historical candles use different key names (close_dollars vs close)."""
    best, vol = None, 0.0
    for x in c:
        e = x.get("end_period_ts")
        if e is None or e > t: continue
        if e > t - 24 * 3600:
            v = f(x.get("volume_fp")) if x.get("volume_fp") is not None else f(x.get("volume"))
            pr = _g(x.get("price"), "mean") or _g(x.get("price"), "close") or _g(x.get("yes_ask"), "close")
            vol += (v or 0) * (pr or 0.5)
        if best is None or e > best.get("end_period_ts"): best = x
    if not best: return None
    yb = _g(best.get("yes_bid"), "close"); ya = _g(best.get("yes_ask"), "close")
    lp = _g(best.get("price"), "close")
    return yb, ya, lp, round(vol, 2), t - best["end_period_ts"]


def do_series(s):
    """List one series' settled markets and fetch checkpoint candles for its sample."""
    tk, cat, fm = s["ticker"], s.get("category"), s.get("fee_multiplier")
    rng = random.Random(f"20261202-{tk}")
    ms = settled_markets(tk)
    lrows = [mrow(m, tk, cat) for m in ms]
    traded = [m for m in ms if (f(m.get("volume_fp")) or 0) > 0]
    ev = {}
    for m in traded: ev.setdefault(m["event_ticker"], []).append(m)
    evs = sorted(ev); rng.shuffle(evs)
    srows = []
    for e in evs[:25]:
        mm = sorted(ev[e], key=lambda m: m["ticker"]); rng.shuffle(mm)
        for m in mm[:4]:
            c = candles(m, tk)
            ct = ts(m["close_time"])
            for name, h in (("A24", 24), ("B6", 6)):
                r = pick(c, ct - h * 3600) if c else None
                srows.append([tk, cat, e, m["ticker"], m["close_time"], m["result"], fm, f(m.get("volume_fp")), name,
                              "hist" if m.get("_hist") else "live"] + (list(r) if r else [None] * 5))
    return lrows, srows


def cmd_settled():
    from concurrent.futures import ThreadPoolExecutor, as_completed
    series = all_series(); save_series(series)
    order = sorted((s for s in series if not (s.get("ticker") or "").startswith("KXMVE")), key=lambda s: s["ticker"])
    random.Random(20261202).shuffle(order)
    budget = float(sys.argv[2]) * 60 if len(sys.argv) > 2 else 125 * 60
    list_f = gzip.open(OUT / "settled_markets.csv.gz", "wt", newline="")
    lw = csv.writer(list_f); lw.writerow(MKT)
    smp_f = gzip.open(OUT / "checkpoints.csv.gz", "wt", newline="")
    sw = csv.writer(smp_f)
    sw.writerow(["series", "category", "event_ticker", "ticker", "close_time", "result", "fee_multiplier", "volume",
                 "cp", "src", "yes_bid", "yes_ask", "last", "vol24_usd", "lag_s"])
    t_start = time.time(); done = 0
    with ThreadPoolExecutor(6) as ex:
        it = iter(order); futs = set()
        for _ in range(12):
            s = next(it, None)
            if s: futs.add(ex.submit(do_series, s))
        while futs:
            fin = next(as_completed(futs)); futs.remove(fin)
            try:
                lrows, srows = fin.result()
                lw.writerows(lrows); sw.writerows(srows)
            except Exception as e:
                print("series failed:", e)
            done += 1
            if time.time() - t_start < budget:
                s = next(it, None)
                if s: futs.add(ex.submit(do_series, s))
            if done % 200 == 0:
                print(f"{done}/{len(order)} series, calls {NCALL}, {time.time()-t_start:.0f}s", flush=True)
                smp_f.flush(); list_f.flush()
    list_f.close(); smp_f.close()
    print("done; series", done, "calls", NCALL)


if __name__ == "__main__":
    {"open": cmd_open, "settled": cmd_settled}[sys.argv[1]]()
