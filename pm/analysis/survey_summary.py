#!/usr/bin/env python3
"""Summaries of the open-market snapshots. usage: survey_summary.py <odds-archiver dir> <outdir>"""
import sys, pandas as pd
src, out = sys.argv[1], sys.argv[2]
o = pd.read_csv(f"{src}/data/pm/kalshi/open_markets.csv.gz")
o["spread"] = o.yes_ask - o.yes_bid; o["mid"] = (o.yes_ask + o.yes_bid) / 2
o["two"] = (o.yes_bid > 0) & (o.yes_ask < 1)
o["ct"] = pd.to_datetime(o.close_time, utc=True, errors="coerce", format="ISO8601")
now = pd.Timestamp("2026-12-02T21:42Z")
o["days"] = (o.ct - now).dt.total_seconds() / 86400
o["v24usd"] = o.volume_24h * o.mid.fillna(.5); o["ask_usd"] = o.yes_ask_size * o.yes_ask
near = o[(o.days > 0) & (o.days <= 14)]
act = near[near.two & near.mid.between(.05, .95)]
g = near.groupby("category").agg(markets=("ticker", "size"), series=("series", "nunique"), traded_24h_usd=("v24usd", "sum"))
g["live_markets_5_95c"] = act.groupby("category").size()
g["median_spread_c"] = act.groupby("category").spread.median() * 100
g["median_best_ask_usd"] = act.groupby("category").ask_usd.median()
g["share_traded_24h"] = act.assign(t=act.volume_24h > 0).groupby("category").t.mean()
txt = ["# Kalshi open markets, snapshot 2026-12-02 21:42 UTC\n",
       "Markets closing within 14 days, combos (KXMVE) excluded. 'Live' = two-sided quote with mid 5-95c. Volumes in dollars (contracts x mid).\n",
       g.sort_values("traded_24h_usd", ascending=False).round(2).to_markdown(), "\n"]
def top(df, by, n):
    h = df.groupby(by).agg(markets=("ticker", "size"), median_spread_c=("spread", lambda x: 100 * x.median()),
                           traded_24h_usd=("v24usd", "sum"), median_best_ask_usd=("ask_usd", "median"))
    return h.sort_values("traded_24h_usd", ascending=False).head(n).round(1).to_markdown()
txt += ["\n## Sports series, top 50 by 24h volume\n", top(act[act.category == "Sports"], "series", 50),
        "\n\n## Non-sports series, top 50 by 24h volume\n", top(act[act.category != "Sports"], ["category", "series"], 50), "\n"]
open(f"{out}/survey_kalshi_open.md", "w").write("\n".join(txt))
d = pd.read_csv(f"{src}/data/pm/polymarket_us/open_markets.csv.gz")
d["two"] = d.best_bid.notna() & d.best_ask.notna(); d["spread"] = d.best_ask - d.best_bid; d["mid"] = (d.best_ask + d.best_bid) / 2
a = d[d.two & d.mid.between(.05, .95)]
g = d.groupby("category").agg(sampled=("slug", "size"), two_sided=("two", "mean"))
g["live_5_95c"] = a.groupby("category").size(); g["median_spread_c"] = a.groupby("category").spread.median() * 100
g["median_ask_depth_within_5c_usd"] = a.groupby("category").ask_depth_5c_usd.median()
h = a[a.category == "sports"].groupby(["league", "sports_market_type"]).agg(n=("slug", "size"), median_spread_c=("spread", lambda x: 100 * x.median()), median_ask_depth_usd=("ask_depth_5c_usd", "median")).sort_values("n", ascending=False).head(40)
open(f"{out}/survey_polymarket_us.md", "w").write("\n".join([
    "# Polymarket US (polymarket.us, the CFTC-regulated US exchange) current markets, 2026-12-03 00:07 UTC\n",
    "Public gateway, no login. 67,958 markets listed; 44,279 end within 3 weeks: sports 42,634, crypto 1,272, culture 481, climate 258, macro 153, geopolitics 84, technology 19, finance 12, politics 8. Books read for a random 4,000 (all categories but sports capped at 1,500, sports 2,500). Public price history is not offered, so no calibration test is possible here.\n",
    g.round(2).to_markdown(), "\n\n## Sports by league and market type (live markets)\n", h.round(1).to_markdown(), "\n"]))
print("ok")
