#!/usr/bin/env python3
"""Part A of PREREGISTRATION_POPCULTURE.md. usage: popculture_a.py <checkpoints.csv.gz> <outdir> <dev|holdout>"""
import sys, re, numpy as np, pandas as pd, statsmodels.api as sm
cp_path, outdir, which = sys.argv[1:4]
def fam(s):
    if s == "KXRT": return "RT"
    if s.startswith("KXNETFLIXRANK"): return "NETFLIX"
    if s in ("KXTOPSONG", "KXRANKLISTSONGTOP10", "KXTOPALBUM", "KXALBUMDEBUT") or s.startswith(("KXBILLBOARDRUNNERUP", "KXBBCHARTPOSITION")): return "BILLBOARD"
    if s in ("KXALBUMEQUIV", "KXPUREALBUMS"): return "ALBUMSALES"
    if s.startswith(("KXSPOTIFY", "KXARTISTSTREAMS", "KXALBUMSTREAMSU")) or s in ("KXSPOTSTREAMSUSA", "KXARTISTVS"): return "SPOTIFY"
    if s.startswith(("KXYTVIEWS", "KXYTDAILYTOPVIDEO")): return "YOUTUBE"
    return "OTHER"
d = pd.read_csv(cp_path)
d["fam"] = d.series.map(fam)
d["ct"] = pd.to_datetime(d.close_time, utc=True, format="ISO8601")
d = d[(d.ct >= "2025-12-01") & (d.ct < "2026-12-01")]
d["split"] = np.where(d.ct < pd.Timestamp("2026-07-01", tz="UTC"), "dev", "holdout")
d["y"] = (d.result == "yes").astype(int)
d = d[d.yes_bid.notna() & d.yes_ask.notna() & (d.yes_bid > 0) & (d.yes_ask < 1) & (d.yes_ask > d.yes_bid) & (d.yes_ask - d.yes_bid <= 0.10 + 1e-9)].copy()
d["mid"] = (d.yes_bid + d.yes_ask) / 2
fee = lambda p, m: np.ceil(np.round(0.07 * m * p * (1 - p) * 100, 6)) / 100
m = d.fee_multiplier.fillna(1.0)
cy = d.yes_ask + fee(d.yes_ask, m); cn = (1 - d.yes_bid) + fee(1 - d.yes_bid, m)
d["r_yes"] = (d.y - cy) / cy; d["r_no"] = ((1 - d.y) - cn) / cn
d.to_csv(f"{outdir}/checkpoints_quoted.csv.gz", index=False)
side = pd.concat([d.assign(px=d.yes_ask, r=d.r_yes, win=d.y, side="yes"), d.assign(px=1 - d.yes_bid, r=d.r_no, win=1 - d.y, side="no")])
side["band"] = pd.cut(side.px, [0, .2, .5, .7, .85, .95, 1], include_lowest=True)
rng = np.random.default_rng(5)
def boot(b):
    u, inv = np.unique(b.event_ticker.values, return_inverse=True)
    s = np.bincount(inv, weights=b.r.values); n = np.bincount(inv)
    if len(u) < 5: return (np.nan, np.nan)
    v = [s[k].sum() / n[k].sum() for k in (rng.integers(0, len(u), len(u)) for _ in range(1000))]
    return np.percentile(v, [2.5, 97.5])
x = d[d.split == which]; xs = side[side.split == which]
out = [f"# Pop culture Part A: {which}\n", f"{len(x)} quoted checkpoints, {x.ticker.nunique()} markets, {x.event_ticker.nunique()} events\n"]
rows = []
for (f, cp), g in x.groupby(["fam", "cp"]):
    if len(g) < 30: continue
    X = sm.add_constant(np.log(g.mid / (1 - g.mid)).values)
    try:
        r = sm.GLM(g.y.values, X, family=sm.families.Binomial()).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(g.event_ticker)[0]})
        b, se, a = r.params[1], r.bse[1], r.params[0]
    except Exception: b = se = a = np.nan
    rows.append([f, cp, len(g), g.event_ticker.nunique(), round(100 * (g.yes_ask - g.yes_bid).median(), 1), round(g.vol24_usd.median(), 0), round(b, 2), round(se, 2), round(a, 2)])
out.append("Calibration (slope above 1 = cheap side overpriced):\n\n" + pd.DataFrame(rows, columns=["family", "cp", "markets", "events", "med_spread_c", "med_vol24_usd", "slope", "se", "intercept"]).to_markdown(index=False))
rows = []
for (f, cp, bd), g in xs.groupby(["fam", "cp", "band"], observed=True):
    if len(g) < 30: continue
    lo, hi = boot(g)
    rows.append([f, cp, str(bd), len(g), g.event_ticker.nunique(), round(g.win.mean(), 3), round(g.px.mean(), 3), round(100 * g.r.mean(), 1), f"[{100*lo:.1f}, {100*hi:.1f}]", round(g.vol24_usd.median(), 0)])
out.append("\n\nBuy a side at its ask, hold to settlement (after fee):\n\n" + pd.DataFrame(rows, columns=["family", "cp", "price_band", "bets", "events", "win_rate", "avg_ask", "ret_%", "95%CI", "med_vol24_usd"]).to_markdown(index=False))
t = "\n".join(out); open(f"{outdir}/partA_{which}.md", "w").write(t); print(t)
