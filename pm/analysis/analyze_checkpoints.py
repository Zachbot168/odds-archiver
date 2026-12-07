#!/usr/bin/env python3
"""Score the pre-registered Kalshi checkpoint test (PREREGISTRATION.md).
usage: python analyze_checkpoints.py <checkpoints.csv.gz> <series.csv.gz> <outdir> [dev|holdout|both]"""
import sys, math, numpy as np, pandas as pd
import statsmodels.api as sm
cp_path, series_path, outdir = sys.argv[1:4]
which = sys.argv[4] if len(sys.argv) > 4 else "dev"
rng = np.random.default_rng(20261202)
d = pd.read_csv(cp_path)
d["ct"] = pd.to_datetime(d.close_time, utc=True, format="ISO8601")
d["y"] = (d.result == "yes").astype(int)
d["split"] = np.where(d.ct < pd.Timestamp("2026-07-01", tz="UTC"), "dev", "holdout")
n0 = len(d)
MAXSPREAD = float(sys.argv[5]) if len(sys.argv) > 5 else 0.10
# A real quote: both sides present and spread at most MAXSPREAD (added 2026-12-03 before the holdout was scored:
# 1c/99c placeholder quotes are not prices anyone can trade at; Burgi et al. use 20c)
d = d[d.yes_bid.notna() & d.yes_ask.notna() & (d.yes_ask > d.yes_bid) & (d.yes_bid > 0) & (d.yes_ask < 1)
      & (d.yes_ask - d.yes_bid <= MAXSPREAD + 1e-9)].copy()
d["mid"] = (d.yes_bid + d.yes_ask) / 2
d["spread"] = d.yes_ask - d.yes_bid
fm = d.fee_multiplier.fillna(1.0)
def fee(p, m):  # per contract, rounded up to the cent (conservative)
    return np.ceil(np.round(0.07 * m * p * (1 - p) * 100, 6)) / 100
# Two possible taker trades per market
yes = pd.DataFrame({"px": d.yes_ask, "win": d.y, "m": fm})
no = pd.DataFrame({"px": 1 - d.yes_bid, "win": 1 - d.y, "m": fm})
def ret(t):
    c = t.px + fee(t.px, t.m)
    return (t.win - c) / c
d["r_yes"] = ret(yes).values; d["r_no"] = ret(no).values
d["r_yes_mid"] = ((d.y - d.mid) / d.mid).values
d["r_no_mid"] = (((1 - d.y) - (1 - d.mid)) / (1 - d.mid)).values
# side-price view: every (market, side) as a bet bought at its ask
side = pd.concat([
    pd.DataFrame({"category": d.category, "series": d.series, "event": d.event_ticker, "cp": d.cp, "split": d.split,
                  "px": d.yes_ask, "mid": d.mid, "r": d.r_yes, "r_mid": d.r_yes_mid, "win": d.y, "vol24": d.vol24_usd, "side": "yes"}),
    pd.DataFrame({"category": d.category, "series": d.series, "event": d.event_ticker, "cp": d.cp, "split": d.split,
                  "px": 1 - d.yes_bid, "mid": 1 - d.mid, "r": d.r_no, "r_mid": d.r_no_mid, "win": 1 - d.y, "vol24": d.vol24_usd, "side": "no"})])
BINS = [0, .05, .15, .30, .50, .70, .85, .95, 1.0]
side["bucket"] = pd.cut(side.px, BINS, include_lowest=True)

def boot_mean(df, col="r", B=400):
    ev = df.event.values; u, inv = np.unique(ev, return_inverse=True)
    s = np.bincount(inv, weights=df[col].values); n = np.bincount(inv)
    if len(u) < 5: return (np.nan, np.nan)
    m = []
    for _ in range(B):
        k = rng.integers(0, len(u), len(u)); m.append(s[k].sum() / n[k].sum())
    return tuple(np.percentile(m, [2.5, 97.5]))

def slope(df):
    x = np.log(df["mid"] / (1 - df["mid"])); X = sm.add_constant(x.values)
    try:
        r = sm.GLM(df["win"].values, X, family=sm.families.Binomial()).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(df["event_ticker"] if "event_ticker" in df else df["event"])[0]})
        return r.params[1], r.bse[1], r.params[0]
    except Exception:
        return (np.nan,) * 3

out = []
sel = d if which == "both" else d[d.split == which]
ssel = side if which == "both" else side[side.split == which]
out.append(f"# Kalshi checkpoint test: {which}\n\nRows with checkpoint rows read: {n0}; with a two-sided quote: {len(d)} ({d.ticker.nunique()} markets, {d.event_ticker.nunique()} events, {d.series.nunique()} series)\n")
for cp in ["A24", "B6"]:
    x = sel[sel.cp == cp]; xs = ssel[ssel.cp == cp]
    out.append(f"\n## Checkpoint {cp} ({'24' if cp=='A24' else '6'} hours before close): {len(x)} markets, {x.event_ticker.nunique()} events\n")
    rows = []
    for cat, g in x.groupby("category"):
        if len(g) < 40: continue
        # one row per market for calibration: use YES side
        gg = g.assign(win=g.y)
        b, se, a = slope(gg)
        rows.append([cat, len(g), g.event_ticker.nunique(), round(g.spread.median() * 100, 1), round(g.vol24_usd.median(), 0),
                     round(b, 2), round(se, 2), round(a, 2), round(g.y.mean() - g.mid.mean(), 3)])
    t = pd.DataFrame(rows, columns=["category", "markets", "events", "med_spread_c", "med_vol24_usd", "slope_b", "se", "intercept_a", "yes_rate_minus_mid"])
    out.append("Calibration (slope above 1 = longshots overpriced):\n\n" + t.sort_values("markets", ascending=False).to_markdown(index=False) + "\n")
    # Returns by price bucket of the side bought, all categories pooled, and by category
    rows = []
    for (cat, bk), g in xs.groupby(["category", "bucket"], observed=True):
        if len(g) < 60: continue
        lo, hi = boot_mean(g)
        rows.append([cat, str(bk), len(g), g.event.nunique(), round(g.win.mean(), 3), round(g.px.mean(), 3), round(g.r_mid.mean() * 100, 1), round(g.r.mean() * 100, 1), f"[{lo*100:.1f}, {hi*100:.1f}]"])
    for bk, g in xs.groupby("bucket", observed=True):
        lo, hi = boot_mean(g)
        rows.append(["ALL", str(bk), len(g), g.event.nunique(), round(g.win.mean(), 3), round(g.px.mean(), 3), round(g.r_mid.mean() * 100, 1), round(g.r.mean() * 100, 1), f"[{lo*100:.1f}, {hi*100:.1f}]"])
    t = pd.DataFrame(rows, columns=["category", "price_bought", "bets", "events", "win_rate", "avg_ask", "ret_at_mid_%", "ret_at_ask_after_fee_%", "95%CI_event_boot"])
    out.append("\nReturn per $ of buying a side at its ask and holding (each market counted twice, YES and NO):\n\n" + t.to_markdown(index=False) + "\n")
open(f"{outdir}/checkpoint_results_{which}_spread{int(MAXSPREAD*100)}.md", "w").write("\n".join(out))
d.to_csv(f"{outdir}/checkpoints_clean.csv.gz", index=False)
side.to_csv(f"{outdir}/sides_clean.csv.gz", index=False)
print("\n".join(out)[:20000])
