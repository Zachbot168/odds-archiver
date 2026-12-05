"""Candidate rules: score on a split. usage: rules.py <split> [rules to show]"""
import sys, numpy as np, pandas as pd
R = "/mnt/project-files/prediction-markets/results"
d = pd.read_csv(f"{R}/checkpoints_clean.csv.gz")  # spread <= 10c already applied
rng = np.random.default_rng(7)
def boot(df, col="r", B=1000):
    u, inv = np.unique(df.event_ticker.values, return_inverse=True)
    s = np.bincount(inv, weights=df[col].values); n = np.bincount(inv)
    m = [s[k].sum() / n[k].sum() for k in (rng.integers(0, len(u), len(u)) for _ in range(B))]
    return np.percentile(m, [2.5, 97.5])
def bets(df, side, lo, hi, use_fav=False):
    """side 'yes'/'no'/'fav' (higher-priced side). price band on the ask of the side bought."""
    out = []
    for s in (["yes", "no"] if side in ("fav", "any") else [side]):
        px = df.yes_ask if s == "yes" else 1 - df.yes_bid
        r = df.r_yes if s == "yes" else df.r_no
        m = (px > lo) & (px <= hi)
        if side == "fav": m &= (df.mid >= 0.5) if s == "yes" else (df.mid < 0.5)
        out.append(df[m].assign(r=r[m], px=px[m], side=s))
    return pd.concat(out)
split = sys.argv[1]
x = d[d.split == split]
RULES = {
  "W1 weather A24 buy side priced 70-95c": (("Climate and Weather",), "A24", "any", .70, .95),
  "W2 weather B6 buy side priced 70-95c": (("Climate and Weather",), "B6", "any", .70, .95),
  "P1 politics A24 buy YES 5-95c": (("Politics",), "A24", "yes", .05, .95),
  "P2 politics B6 buy YES 5-95c": (("Politics",), "B6", "yes", .05, .95),
  "M1 mentions A24 buy NO 5-95c": (("Mentions",), "A24", "no", .05, .95),
  "M2 mentions B6 buy NO 5-95c": (("Mentions",), "B6", "no", .05, .95),
  "E1 entertainment B6 buy side 85-99c": (("Entertainment",), "B6", "any", .85, .99),
  "A1 all A24 buy side 85-95c": (None, "A24", "any", .85, .95),
  "S1 sports A24 buy side 85-99c": (("Sports",), "A24", "any", .85, .99),
}
rows = []
for name, (cats, cp, side, lo, hi) in RULES.items():
    g = x[(x.cp == cp) & (x.category.isin(cats) if cats else True)]
    b = bets(g, side, lo, hi)
    if len(b) < 10: rows.append([name, len(b)] + [None] * 6); continue
    lo95, hi95 = boot(b)
    rows.append([name, len(b), b.event_ticker.nunique(), round(b.px.mean(), 3), round(100 * b.r.mean(), 1), f"[{100*lo95:.1f}, {100*hi95:.1f}]", round(b.vol24_usd.median(), 0), round((b.vol24_usd >= 500).mean(), 2)])
t = pd.DataFrame(rows, columns=["rule", "bets", "events", "avg_ask", "ret_after_fee_%", "95%CI", "median_vol24_usd", "share_vol24>=500"])
print(t.to_markdown(index=False))
