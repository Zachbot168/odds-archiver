#!/usr/bin/env python3
"""One-off backfill: every Kalshi trade before tip-off for past NCAAW games.

    python backfill_trades.py --probe                 # try the endpoints on one game
    python backfill_trades.py --month 2026-02         # one month (resumable)

Reads the games already in data/raw/kalshi_backfill/<month>/<event>.json.gz
(written by backfill_kalshi.py, which has the ESPN tip-off time and both team
market tickers) and saves each market's trades up to tip-off to
data/raw/kalshi_trades/<month>/<event>.csv.gz with columns

    market_ticker, created_time, count, yes_price, taker_side

taker_side "yes" means the aggressor bought YES (lifted the YES ask); "no" means
the aggressor bought NO, i.e. hit the YES bid. A resting order to buy YES at
price X therefore fills only against taker_side "no" trades at yes_price <= X.
Used by the liquidity study (how much could really be bet, and at what price).
Kalshi serves older markets from /historical endpoints; both are tried.
No key or account is needed.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import free_sources as fs  # noqa: E402

K = fs.KALSHI
FIELDS = ["market_ticker", "created_time", "count", "yes_price", "taker_side"]


def _f(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def trades(ticker: str, t0: int, t1: int, verbose=False) -> tuple[list[dict], str]:
    """All trades in [t0, t1] (unix seconds). Returns (rows, endpoint used)."""
    for url in (f"{K}/markets/trades", f"{K}/historical/trades"):
        out, cursor, ok = [], None, False
        while True:
            p = {"ticker": ticker, "min_ts": t0, "max_ts": t1, "limit": 1000}
            if cursor:
                p["cursor"] = cursor
            try:
                j = fs._get(url, p, pause=0.06)
            except Exception as e:
                if verbose:
                    print(f"    {url.split('/v2')[1]}: {e}")
                break
            ok = True
            for t in j.get("trades", []):
                yp = _f(t.get("yes_price_dollars"))
                if yp is None:
                    yp = _f(t.get("yes_price"))
                    yp = yp / 100 if yp is not None and yp > 1 else yp
                cnt = _f(t.get("count_fp"))
                if cnt is None:
                    cnt = _f(t.get("count"))
                out.append({"market_ticker": ticker, "created_time": t.get("created_time", ""),
                            "count": cnt, "yes_price": yp, "taker_side": t.get("taker_side", "")})
            cursor = j.get("cursor")
            if not cursor or not j.get("trades"):
                break
        if ok and out:
            return out, url.split("/v2")[1]
        if verbose:
            print(f"    {url.split('/v2')[1]}: ok={ok}, {len(out)} trades")
    return [], ""


def event_window(j: dict) -> tuple[int, int]:
    tip = dt.datetime.fromisoformat(j["tip_off"].replace("Z", "+00:00"))
    return int((tip - dt.timedelta(days=3)).timestamp()), int(tip.timestamp())


def do_month(data: Path, month: str):
    src = data / "raw" / "kalshi_backfill" / month
    dst = data / "raw" / "kalshi_trades" / month
    dst.mkdir(parents=True, exist_ok=True)
    files = sorted(src.glob("*.json.gz"))
    n_done = n_new = n_trades = 0
    used = {}
    for i, f in enumerate(files, 1):
        out = dst / (f.name.replace(".json.gz", ".csv.gz"))
        if out.exists():
            n_done += 1
            continue
        j = json.load(gzip.open(f))
        t0, t1 = event_window(j)
        rows = []
        for tk in j["markets"]:
            r, ep = trades(tk, t0, t1)
            rows += r
            if ep:
                used[ep] = used.get(ep, 0) + 1
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: r["created_time"]))
        with gzip.open(out, "wt") as g:
            g.write(buf.getvalue())
        n_new += 1
        n_trades += len(rows)
        if i % 100 == 0:
            print(f"    {i}/{len(files)} events, {n_trades} trades so far, endpoints {used}", flush=True)
    print(f"  {month}: {len(files)} events, {n_done} done before, {n_new} new, {n_trades} trades, endpoints {used}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", default=str(Path(__file__).resolve().parent / "data"))
    ap.add_argument("--month")
    ap.add_argument("--probe", action="store_true")
    a = ap.parse_args()
    data = Path(a.data)
    if a.probe:
        for month in ("2025-12", "2026-03", "2026-11"):
            fs_ = sorted((data / "raw" / "kalshi_backfill" / month).glob("*.json.gz"))
            if not fs_:
                continue
            j = json.load(gzip.open(fs_[len(fs_) // 2]))
            t0, t1 = event_window(j)
            for tk in j["markets"]:
                r, ep = trades(tk, t0, t1, verbose=True)
                print(f"  {month} {tk}: {len(r)} trades via {ep or 'nothing'}; first {r[:2]}")
        return
    do_month(data, a.month)


if __name__ == "__main__":
    main()
