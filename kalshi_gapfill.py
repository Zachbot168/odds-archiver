#!/usr/bin/env python3
"""Fill a gap in the live Kalshi capture from Kalshi's 1-minute candles.

    python kalshi_gapfill.py --from 2026-11-30T21:05:00Z --to 2026-12-01T00:20:00Z

For every market in the configured series that was open during the gap
(open now, or settled since the gap began), writes one row per change of
bid/ask/last into data/kalshi/<series>/YYYY-MM.csv, the same file the live
archiver uses, with status "gapfill" and captured_at = end of the minute.
"""
import argparse
import datetime as dt
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import free_sources as fs  # noqa: E402

UTC = dt.timezone.utc


def pt(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def markets(series, t0):
    out = {}
    for status in ("open", "settled", "closed"):
        cursor = None
        while True:
            p = {"series_ticker": series, "status": status, "limit": 1000}
            if status != "open":
                p["min_close_ts"] = int(t0.timestamp())
            if cursor:
                p["cursor"] = cursor
            j = fs._get(f"{fs.KALSHI}/markets", p, pause=0.2)
            for m in j.get("markets", []):
                out[m["ticker"]] = m
            cursor = j.get("cursor")
            if not cursor or not j.get("markets"):
                break
    return list(out.values())


def val(q, k):
    if not q:
        return ""
    return q.get(k + "_dollars", q.get(k, "")) or ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="t0", required=True)
    ap.add_argument("--to", dest="t1", required=True)
    ap.add_argument("--data", default=str(Path(__file__).resolve().parent / "data"))
    a = ap.parse_args()
    t0, t1 = pt(a.t0), pt(a.t1)
    cfg = tomllib.loads((Path(__file__).resolve().parent / "config.toml").read_text())
    for series in cfg.get("free", {}).get("kalshi_series", []):
        ms = [m for m in markets(series, t0) if not m.get("open_time") or pt(m["open_time"]) < t1]
        rows = []
        for m in ms:
            j = fs._get(f"{fs.KALSHI}/series/{series}/markets/{m['ticker']}/candlesticks",
                        {"start_ts": int(t0.timestamp()), "end_ts": int(t1.timestamp()), "period_interval": 1},
                        pause=0.1)
            last = None
            for c in j.get("candlesticks") or []:
                bid, ask = val(c.get("yes_bid"), "close"), val(c.get("yes_ask"), "close")
                lp = val(c.get("price"), "close")
                sig = (bid, ask, lp)
                if sig == last or not (bid or ask):
                    continue
                last = sig
                ts = dt.datetime.fromtimestamp(c["end_period_ts"], UTC)
                rows.append({"captured_at": ts.strftime("%Y-%m-%dT%H:%M:%SZ"), "series": series,
                             "event_ticker": m.get("event_ticker", ""), "event_title": "",
                             "market_ticker": m["ticker"], "outcome": m.get("yes_sub_title", ""),
                             "yes_bid": bid, "yes_ask": ask, "yes_bid_size": "", "yes_ask_size": "",
                             "last": lp, "volume": c.get("volume_fp", c.get("volume", "")),
                             "open_interest": c.get("open_interest_fp", c.get("open_interest", "")),
                             "status": "gapfill", "close_time": m.get("close_time", ""),
                             "expected_expiration_time": m.get("expected_expiration_time", "")})
        by_month = {}
        for r in rows:
            by_month.setdefault(r["captured_at"][:7], []).append(r)
        for mo, rs in by_month.items():
            fs._append(Path(a.data) / "kalshi" / series / f"{mo}.csv", fs.KALSHI_FIELDS, rs)
        print(f"{series:<22} {len(ms):>4} markets, {len(rows):>6} gap rows")


if __name__ == "__main__":
    main()
