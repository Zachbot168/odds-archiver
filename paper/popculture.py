#!/usr/bin/env python3
"""Paper trading: favourites in Rotten Tomatoes and Netflix top-10 markets on Kalshi.

Rules: paper/RULES-POPCULTURE-2026-12-05.md (fixed before the first paper bet).
Backtest behind it: algobet-claude prediction-markets/POPCULTURE.md (rule PC1).

Runs after the archiver in the archive-odds workflow (every 30 min):

  1. For each series below, list open markets (Kalshi public API, no key).
  2. A market whose close is 23 to 25 hours away and has no decision yet gets one decision
     row (the quote right now), and a paper bet if the rule fires:
     two-sided quote, spread <= 10c, and one side's ask in (70c, 99c] -> buy that side.
  3. Markets closed more than 2 hours ago are settled from Kalshi's result.
  4. paper/popculture/REPORT.md is rebuilt.

    python paper/popculture.py run            # what the workflow runs
    python paper/popculture.py report         # rebuild REPORT.md from the logs only
    python paper/popculture.py run --test     # write to paper/.cache/test-popculture instead
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import free_sources as fs  # noqa: E402

OUT = ROOT / "paper" / "popculture"
K = fs.KALSHI
UTC = dt.timezone.utc

# ---- rule constants (RULES-POPCULTURE-2026-12-05.md; never change, add a new rule instead)
SERIES = ["KXRT", "KXNETFLIXRANKSHOW", "KXNETFLIXRANKMOVIE", "KXNETFLIXRANKSHOWRUNNERUP",
          "KXNETFLIXRANKMOVIERUNNERUP", "KXNETFLIXRANKSHOWGLOBAL", "KXNETFLIXRANKMOVIEGLOBAL",
          "KXNETFLIXRANKSHOWGLOBAL2", "KXNETFLIXRANKMOVIEGLOBAL2"]
WINDOW_H = (23.0, 25.0)        # decide the first run that finds the close this far away
MAX_SPREAD = 0.10
BAND = (0.70, 0.99)            # ask of the side bought: > 0.70 and <= 0.99
TAKER = 0.07
STAKE_USD = 50.0               # paper dollars per bet, capped at the size shown at the ask
SETTLE_AFTER_H = 2.0
VERDICT_N = 300
MIN_MEDIAN_VOL24 = 500.0

DEC_F = ["ticker", "series", "event_ticker", "title", "close_time", "decided_at", "hours_to_close",
         "yes_bid", "yes_ask", "yes_bid_size", "yes_ask_size", "volume_24h_usd", "fired", "reason"]
BET_F = ["ticker", "series", "event_ticker", "title", "close_time", "placed_at", "side", "price",
         "fee", "cost", "shown_size", "stake_usd"]
SET_F = BET_F + ["volume_24h_usd", "result", "won", "ret", "pnl_usd", "settled_at"]


def f(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def iso(t: dt.datetime) -> str:
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def fee(p: float) -> float:
    """Kalshi taker fee per contract, rounded up to the cent."""
    return math.ceil(round(TAKER * p * (1 - p) * 100, 6)) / 100


def read(name: str) -> list[dict]:
    p = OUT / name
    if not p.exists():
        return []
    with p.open(newline="") as fh:
        return list(csv.DictReader(fh))


def append(name: str, fields: list[str], rows: list[dict]):
    if not rows:
        return
    p = OUT / name
    new = not p.exists()
    with p.open("a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        if new:
            w.writeheader()
        w.writerows(rows)


def open_markets(series: str) -> list[dict]:
    out, cur = [], None
    while True:
        p = {"series_ticker": series, "status": "open", "limit": 200, "with_nested_markets": "true"}
        if cur:
            p["cursor"] = cur
        j = fs._get(f"{K}/events", p, pause=0.15)
        for e in j.get("events", []):
            for m in e.get("markets", []):
                m["_series"] = series
                out.append(m)
        cur = j.get("cursor")
        if not cur or not j.get("events"):
            return out


def market(ticker: str) -> dict:
    for path in (f"{K}/markets/{ticker}", f"{K}/historical/markets/{ticker}"):
        try:
            m = fs._get(path, pause=0.15).get("market")
            if m:
                return m
        except Exception:
            pass
    return {}


def decide(m: dict, now: dt.datetime) -> tuple[dict, dict | None]:
    """The rule. Returns (decision row, bet row or None)."""
    yb, ya = f(m.get("yes_bid_dollars")), f(m.get("yes_ask_dollars"))
    bs, as_ = f(m.get("yes_bid_size_fp")), f(m.get("yes_ask_size_fp"))
    v24 = f(m.get("volume_24h_fp")) or 0.0
    mid = (yb + ya) / 2 if yb is not None and ya is not None else 0.5
    ct = parse(m["close_time"])
    d = {"ticker": m["ticker"], "series": m["_series"], "event_ticker": m.get("event_ticker"),
         "title": (m.get("title") or "")[:120], "close_time": m["close_time"], "decided_at": iso(now),
         "hours_to_close": round((ct - now).total_seconds() / 3600, 2), "yes_bid": yb, "yes_ask": ya,
         "yes_bid_size": bs, "yes_ask_size": as_, "volume_24h_usd": round(v24 * mid, 2), "fired": 0, "reason": ""}
    if yb is None or ya is None or not (0 < yb < ya < 1):
        d["reason"] = "no two-sided quote"
        return d, None
    if ya - yb > MAX_SPREAD + 1e-9:
        d["reason"] = "spread over 10c"
        return d, None
    side = None
    if BAND[0] < ya <= BAND[1]:
        side, price, shown = "yes", ya, as_
    elif BAND[0] < 1 - yb <= BAND[1]:
        side, price, shown = "no", round(1 - yb, 4), bs      # buying NO lifts the YES bid
    if side is None:
        d["reason"] = "no side priced 70-99c"
        return d, None
    fe = fee(price)
    cost = price + fe
    shown_usd = (shown or 0) * price
    d["fired"], d["reason"] = 1, f"buy {side}"
    b = {k: d[k] for k in ("ticker", "series", "event_ticker", "title", "close_time")}
    b.update({"placed_at": iso(now), "side": side, "price": price, "fee": fe, "cost": round(cost, 4),
              "shown_size": shown, "stake_usd": round(min(STAKE_USD, shown_usd), 2)})
    return d, b


def run(now: dt.datetime):
    OUT.mkdir(parents=True, exist_ok=True)
    decided = {r["ticker"] for r in read("decisions.csv")}
    new_d, new_b = [], []
    for s in SERIES:
        try:
            ms = open_markets(s)
        except Exception as e:
            print(f"{s}: listing failed: {e!r}")
            continue
        hrs = sorted((parse(m["close_time"]) - now).total_seconds() / 3600 for m in ms if m.get("close_time"))
        print(f"{s}: {len(ms)} open markets; next closes in " + ", ".join(f"{h:.1f}h" for h in hrs[:3] if h > 0))
        for m in ms:
            if m["ticker"] in decided or not m.get("close_time"):
                continue
            h = (parse(m["close_time"]) - now).total_seconds() / 3600
            if WINDOW_H[0] <= h < WINDOW_H[1]:
                d, b = decide(m, now)
                new_d.append(d)
                if b:
                    new_b.append(b)
    append("decisions.csv", DEC_F, new_d)
    append("bets.csv", BET_F, new_b)
    print(f"decisions {len(new_d)}, bets {len(new_b)}")
    settle(now)


def settle(now: dt.datetime):
    done = {r["ticker"] for r in read("settled.csv")}
    vol = {r["ticker"]: r["volume_24h_usd"] for r in read("decisions.csv")}
    rows = []
    for b in read("bets.csv"):
        if b["ticker"] in done or parse(b["close_time"]) > now - dt.timedelta(hours=SETTLE_AFTER_H):
            continue
        m = market(b["ticker"])
        res = m.get("result")
        if res not in ("yes", "no"):
            continue
        won = int(res == b["side"])
        cost = float(b["cost"])
        r = (won - cost) / cost
        rows.append({**b, "volume_24h_usd": vol.get(b["ticker"], ""), "result": res, "won": won, "ret": round(r, 5),
                     "pnl_usd": round(float(b["stake_usd"] or 0) * r, 2), "settled_at": iso(now)})
    append("settled.csv", SET_F, rows)
    print(f"settled {len(rows)}")


def boot_ci(rows: list[dict], B: int = 2000) -> tuple[float, float]:
    import random
    by = {}
    for r in rows:
        by.setdefault(r["event_ticker"], []).append(float(r["ret"]))
    ev = list(by.values())
    if len(ev) < 5:
        return float("nan"), float("nan")
    rng = random.Random(1)
    means = []
    for _ in range(B):
        pick = [ev[rng.randrange(len(ev))] for _ in ev]
        tot = sum(sum(x) for x in pick)
        n = sum(len(x) for x in pick)
        means.append(tot / n)
    means.sort()
    return means[int(0.025 * B)], means[int(0.975 * B) - 1]


def report(now: dt.datetime):
    OUT.mkdir(parents=True, exist_ok=True)
    dec, bets, st = read("decisions.csv"), read("bets.csv"), read("settled.csv")
    open_b = [b for b in bets if b["ticker"] not in {s["ticker"] for s in st}]
    L = ["# Pop culture paper trading: Rotten Tomatoes and Netflix favourites", "",
         f"Updated {now:%Y-%m-%d %H:%M} UTC. Rules: [RULES-POPCULTURE-2026-12-05.md](../RULES-POPCULTURE-2026-12-05.md). "
         "Paper only. No real money before 2027-01-20.", "",
         f"Markets decided: {len(dec)}. Paper bets: {len(bets)} ({len(open_b)} open, {len(st)} settled).", ""]

    def line(name, rows):
        if not rows:
            return f"| {name} | 0 | | | | | | |"
        n = len(rows)
        r = [float(x["ret"]) for x in rows]
        lo, hi = boot_ci(rows)
        v = sorted(float(x["volume_24h_usd"] or 0) for x in rows)
        med = v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2
        pnl = sum(float(x["pnl_usd"] or 0) for x in rows)
        stake = sum(float(x["stake_usd"] or 0) for x in rows)
        return (f"| {name} | {n} | {len({x['event_ticker'] for x in rows})} | {100*sum(int(x['won']) for x in rows)/n:.1f}% | "
                f"{100*sum(r)/n:+.2f}% | [{100*lo:+.2f}, {100*hi:+.2f}] | ${med:,.0f} | ${pnl:+,.2f} on ${stake:,.0f} |")

    L += ["| Group | Settled bets | Events | Won | Return per $ after fee | 95% range (by event) | Median $ traded in prior 24h | Paper P&L (stake capped at shown size) |",
          "|---|---|---|---|---|---|---|---|", line("All (the verdict)", st),
          line("Rotten Tomatoes", [x for x in st if x["series"] == "KXRT"]),
          line("Netflix", [x for x in st if x["series"] != "KXRT"]), ""]
    if len(st) >= VERDICT_N:
        lo, _ = boot_ci(st)
        v = sorted(float(x["volume_24h_usd"] or 0) for x in st)
        med = v[len(v) // 2]
        ok = lo > 0 and med >= MIN_MEDIAN_VOL24
        L.append(f"**Verdict ({len(st)} settled bets): {'PASS' if ok else 'FAIL'}.** Needs the 95% range above 0 and a median of $500+ traded.")
    else:
        L.append(f"Verdict at {VERDICT_N} settled bets ({len(st)} so far). Backtest (Jul-Nov 2026): +1.6% per $ "
                 "[-0.1, +3.1] on 494 bets, which narrowly failed.")
    L += ["", "Bets fire when a market's close is 23 to 25 hours away. Kalshi's taker fee is included. "
          "Logs: decisions.csv (every market checked), bets.csv, settled.csv."]
    (OUT / "REPORT.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["run", "report"])
    ap.add_argument("--test", action="store_true", help="write to paper/.cache/test-popculture")
    a = ap.parse_args()
    if a.test:
        OUT = ROOT / "paper" / ".cache" / "test-popculture"
    now = dt.datetime.now(UTC)
    if a.cmd == "run":
        run(now)
    report(now)
