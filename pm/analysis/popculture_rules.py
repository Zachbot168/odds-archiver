"""Pop culture frozen rules. usage: popculture_rules.py <dev|holdout>"""
import sys, numpy as np, pandas as pd
R = "/mnt/project-files/prediction-markets/results/popculture"
d = pd.read_csv(f"{R}/checkpoints_quoted.csv.gz")
side = pd.concat([d.assign(px=d.yes_ask, r=d.r_yes, win=d.y), d.assign(px=1 - d.yes_bid, r=d.r_no, win=1 - d.y)])
rng = np.random.default_rng(9)
def boot(b):
    u, inv = np.unique(b.event_ticker.values, return_inverse=True)
    s = np.bincount(inv, weights=b.r.values); n = np.bincount(inv)
    v = [s[k].sum() / n[k].sum() for k in (rng.integers(0, len(u), len(u)) for _ in range(2000))]
    return np.percentile(v, [2.5, 97.5])
CHART = ["RT", "NETFLIX", "BILLBOARD", "ALBUMSALES"]
RULES = {
 "PC1 (primary) chart families, 24h out, buy side priced 70-99c": (CHART, ["A24"], .70, .99),
 "PC2 chart families, 72h out, buy side 70-99c": (CHART, ["C72"], .70, .99),
 "PC3 chart families, 6h out, buy side 70-99c": (CHART, ["B6"], .70, .99),
 "PC4 chart families, 24h out, buy side 70-95c": (CHART, ["A24"], .70, .95),
 "PC5 Netflix only, 24h out, buy side 70-99c": (["NETFLIX"], ["A24"], .70, .99),
 "PC6 Spotify, 24h out, buy side 70-99c (control)": (["SPOTIFY"], ["A24"], .70, .99),
}
x = side[side.split == sys.argv[1]]
rows = []
for name, (fams, cps, lo, hi) in RULES.items():
    b = x[x.fam.isin(fams) & x.cp.isin(cps) & (x.px > lo) & (x.px <= hi)]
    if len(b) < 10: rows.append([name, len(b)] + [None] * 7); continue
    l, h = boot(b)
    stake_w = (b.win - (b.r * 0 + 1) * 0).sum()
    rows.append([name, len(b), b.event_ticker.nunique(), round(b.px.mean(), 3), round(b.win.mean(), 3), round(100 * b.r.mean(), 2), f"[{100*l:.2f}, {100*h:.2f}]", round(b.vol24_usd.median(), 0), round((b.vol24_usd >= 500).mean(), 2)])
print(pd.DataFrame(rows, columns=["rule", "bets", "events", "avg_ask", "win_rate", "ret_after_fee_%", "95%CI", "med_vol24_usd", "share_vol24>=500"]).to_markdown(index=False))
