#!/usr/bin/env python3
"""Probe what free tennis data exists (thread "Test low-tier tennis value bets").

    python tennis/probe.py kalshi     # tennis series, settled match counts by month, one sample market + candles
    python tennis/probe.py oddspapi   # 1 quota call (/fixtures) + 2 /historical-odds calls

Public Kalshi endpoints (no key). OddsPapi needs ODDSPAPI_KEY; the key is never printed.
Output: data/tennis/probe/.
"""
from __future__ import annotations
import collections, gzip, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

K = "https://api.elections.kalshi.com/trade-api/v2"
OP = "https://api.oddspapi.io/v4"
UA = {"User-Agent": "odds-archiver/1.0 (personal research)", "Accept": "application/json"}
OUT = Path("data/tennis/probe"); OUT.mkdir(parents=True, exist_ok=True)
T0 = int(datetime(2025, 6, 1, tzinfo=timezone.utc).timestamp())
UTC = timezone.utc


def get(url, p=None, pause=0.25, tries=5):
    q = url + ("?" + urllib.parse.urlencode(p) if p else "")
    for a in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(q, headers=UA), timeout=60) as r:
                b = json.loads(r.read())
            time.sleep(pause)
            return b
        except urllib.error.HTTPError as e:
            body = e.read()[:400].decode("utf8", "replace")
            if e.code in (429,) or e.code >= 500:
                print("  http", e.code, body[:200]); time.sleep(3 * 2 ** a); continue
            return {"_error": e.code, "_body": body}
        except Exception as e:  # noqa: BLE001
            print("  err", type(e).__name__, e); time.sleep(3 * 2 ** a)
    return {"_error": "gave up"}


def ts(s):
    return int(datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()) if s else None


def kalshi():
    series, cur = [], None
    while True:
        p = {"limit": 1000}
        if cur: p["cursor"] = cur
        j = get(f"{K}/series", p)
        series += j.get("series", [])
        cur = j.get("cursor")
        if not cur or not j.get("series"): break
    ten = [s for s in series if "tennis" in json.dumps(s).lower() or any(
        x in (s.get("ticker") or "") for x in ("ATP", "WTA", "ITF", "CHALL", "TENNIS", "UTR"))]
    print("tennis-like series:", len(ten))
    rows = []
    for s in ten:
        rows.append({k: s.get(k) for k in ("ticker", "title", "category", "tags", "frequency", "fee_type", "fee_multiplier")})
    (OUT / "kalshi_tennis_series.json").write_text(json.dumps(rows, indent=1))
    for r in rows: print(" ", r["ticker"], "|", r["title"], "|", r["fee_type"], r["fee_multiplier"])

    targets = ["KXITFMATCH", "KXITFWMATCH", "KXATPCHALLENGERMATCH", "KXWTACHALLENGERMATCH", "KXATPMATCH", "KXWTAMATCH"]
    summary = {}
    for st in targets:
        months = collections.Counter(); n = 0; sample = None
        for base in (f"{K}/markets", f"{K}/historical/markets"):
            cur = None
            for _ in range(200):
                p = {"series_ticker": st, "limit": 1000, "min_close_ts": T0}
                if "historical" not in base: p["status"] = "settled"
                if cur: p["cursor"] = cur
                j = get(base, p)
                ms = j.get("markets", [])
                for m in ms:
                    if m.get("result") not in ("yes", "no"): continue
                    n += 1
                    months[(m.get("close_time") or "")[:7]] += 1
                    if sample is None and "historical" not in base: sample = m
                    if sample is None: sample = m
                cur = j.get("cursor")
                if not cur or not ms: break
        summary[st] = {"settled_markets": n, "by_month": dict(sorted(months.items()))}
        print(st, n, dict(sorted(months.items())))
        if sample:
            (OUT / f"sample_market_{st}.json").write_text(json.dumps(sample, indent=1))
            ct = ts(sample["close_time"])
            ev = get(f"{K}/events/{sample['event_ticker']}")
            (OUT / f"sample_event_{st}.json").write_text(json.dumps(ev, indent=1)[:20000])
            for u in (f"{K}/series/{st}/markets/{sample['ticker']}/candlesticks",
                      f"{K}/historical/markets/{sample['ticker']}/candlesticks"):
                c = get(u, {"start_ts": ct - 3 * 86400, "end_ts": ct, "period_interval": 60})
                if c.get("candlesticks"):
                    (OUT / f"sample_candles_{st}.json").write_text(json.dumps(c, indent=1)[:200000])
                    print("  candles:", len(c["candlesticks"]), "from", u.split("/trade-api/v2")[1][:40])
                    break
    (OUT / "kalshi_counts.json").write_text(json.dumps(summary, indent=1))
    # open tennis markets right now: how far ahead are they listed, and quoted size
    openrows = []
    for st in targets:
        j = get(f"{K}/markets", {"series_ticker": st, "status": "open", "limit": 1000})
        for m in j.get("markets", []):
            openrows.append({k: m.get(k) for k in ("ticker", "event_ticker", "title", "open_time", "close_time",
                             "expected_expiration_time", "yes_bid_dollars", "yes_ask_dollars", "yes_bid_size_fp",
                             "yes_ask_size_fp", "volume_fp", "volume_24h_fp", "liquidity_dollars", "rules_primary")})
    (OUT / "kalshi_open_tennis.json").write_text(json.dumps(openrows, indent=1))
    print("open tennis markets:", len(openrows))


def oddspapi():
    key = (os.environ.get("ODDSPAPI_KEY") or "").strip()
    if not key: sys.exit("no ODDSPAPI_KEY")
    now = datetime.now(UTC)
    p = {"sportId": 12, "from": (now - timedelta(days=3)).strftime("%Y-%m-%d"), "to": now.strftime("%Y-%m-%d"), "apiKey": key}
    j = get(f"{OP}/fixtures", p, pause=2.5, tries=2)
    if isinstance(j, dict) and j.get("_error"):
        print("fixtures error:", j["_error"], j.get("_body"))
        (OUT / "oddspapi_status.json").write_text(json.dumps({"fixtures": j, "at": now.isoformat()}, indent=1))
        # try historical-odds anyway on nothing: needs a fixture id, so stop here
        return
    fx = j if isinstance(j, list) else j.get("data") or j.get("fixtures") or []
    print("fixtures:", len(fx))
    cats = collections.Counter((f.get("categoryName"), bool(f.get("hasOdds"))) for f in fx)
    for k, v in cats.most_common(): print(" ", k, v)
    with gzip.open(OUT / "oddspapi_fixtures_sample.json.gz", "wt") as fh: json.dump(fx, fh)
    done = [f for f in fx if (f.get("categoryName") or "").startswith(("ITF", "Challenger"))
            and f.get("startTime") and ts(f["startTime"]) < now.timestamp() - 6 * 3600 and f.get("hasOdds")]
    out = {}
    for f in done[:2]:
        h = get(f"{OP}/historical-odds", {"fixtureId": f["fixtureId"], "bookmakers": "pinnacle,kalshi", "apiKey": key},
                pause=5.2, tries=2)
        out[f["fixtureId"]] = h
        if h.get("_error"): print("historical error", h["_error"], h.get("_body")); continue
        for b, v in (h.get("bookmakers") or {}).items():
            mk = (v.get("markets") or {}).get("121") or {}
            for oc, o in (mk.get("outcomes") or {}).items():
                snaps = (o.get("players") or {}).get("0") or []
                print(" ", f["fixtureId"], f.get("categoryName"), b, oc, "snapshots", len(snaps),
                      snaps[0].get("createdAt") if snaps else None, snaps[-1].get("createdAt") if snaps else None)
    with gzip.open(OUT / "oddspapi_hist_sample.json.gz", "wt") as fh: json.dump(out, fh)


if __name__ == "__main__":
    {"kalshi": kalshi, "oddspapi": oddspapi}[sys.argv[1]]()
