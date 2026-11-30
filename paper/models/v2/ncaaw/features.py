"""Extra pre-game features for model v2. Every feature for a game uses only
information available before that game starts.

  rest            days since each team's previous game (capped), back-to-back flags
  road_trip       consecutive non-home games for each team before this one
  massey          margin rating from a recency-weighted ridge regression on this
                  season's results so far, shrunk toward last season's rating
  continuity      share of last season's minutes from players who have already played
                  for the team this season (player box scores, 2017+)
  missing         share of the team's season-to-date minutes from players who did not
                  play in the team's most recent game (an availability proxy)
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def _team_long(g):
    cols = ["game_id", "season", "start", "neutral_site", "completed"]
    h = g[cols + ["home_id"]].rename(columns={"home_id": "team"}).assign(side="home", at_home=~g.neutral_site)
    a = g[cols + ["away_id"]].rename(columns={"away_id": "team"}).assign(side="away", at_home=False)
    return pd.concat([h, a]).sort_values(["start", "game_id"])


def rest_features(g: pd.DataFrame) -> pd.DataFrame:
    t = _team_long(g)
    t["prev"] = t.groupby(["team", "season"]).start.shift()
    t["rest"] = ((t.start - t.prev).dt.total_seconds() / 86400).clip(upper=7)
    t["rest"] = t.rest.fillna(7)
    # road trip: number of consecutive previous games not at home
    t["away_flag"] = (~t.at_home).astype(int)
    def streak(x):
        out, c = [], 0
        for v in x:
            out.append(c)
            c = c + 1 if v else 0
        return out
    t["road_trip"] = t.groupby(["team", "season"]).away_flag.transform(lambda s: pd.Series(streak(s.values), index=s.index))
    w = t.pivot_table(index="game_id", columns="side", values=["rest", "road_trip"])
    w.columns = [f"{a}_{b}" for a, b in w.columns]
    return g[["game_id"]].join(w, on="game_id").drop(columns="game_id").set_axis(g.index)


def massey_features(g: pd.DataFrame, lam=3.0, half_life_days=1000.0, carry=1.0, hca=3.0,
                    mov_cap=30.0) -> pd.Series:
    """Pre-game margin-rating difference (home minus away, points, without home court).
    Solved once per game day from completed games earlier in the season."""
    out = pd.Series(np.nan, index=g.index)
    prior: dict = {}
    for season, sg in g.groupby("season", sort=True):
        teams = pd.unique(pd.concat([sg.home_id, sg.away_id]))
        ix = {t: i for i, t in enumerate(teams)}
        r0 = np.array([prior.get(t, 0.0) * carry for t in teams])
        if np.isfinite(r0).any():
            r0 = r0 - r0.mean()
        done = sg[sg.completed]
        hi = done.home_id.map(ix).to_numpy(); ai = done.away_id.map(ix).to_numpy()
        y = done.margin.clip(-mov_cap, mov_cap).to_numpy() - np.where(done.neutral_site, 0, hca)
        epoch = pd.Timestamp("1970-01-01", tz="UTC")
        ts = ((done.start - epoch).dt.total_seconds() / 86400).to_numpy()   # days since epoch
        n = len(teams)
        days = sg.start.dt.floor("D")
        dnum = ((days - epoch).dt.total_seconds() / 86400).to_numpy()
        r = r0.copy()
        for day in np.unique(dnum):
            m = ts < day
            if m.any():
                age = day - ts[m]
                w = 0.5 ** (age / half_life_days)
                A = np.zeros((n, n)); b = lam * r0.copy()
                np.add.at(A, (hi[m], hi[m]), w); np.add.at(A, (ai[m], ai[m]), w)
                np.add.at(A, (hi[m], ai[m]), -w); np.add.at(A, (ai[m], hi[m]), -w)
                np.add.at(b, hi[m], w * y[m]); np.add.at(b, ai[m], -w * y[m])
                A[np.diag_indices(n)] += lam
                r = np.linalg.solve(A, b)
            sel = dnum == day
            idx = sg.index[sel]
            out.loc[idx] = r[sg.home_id[sel].map(ix).to_numpy()] - r[sg.away_id[sel].map(ix).to_numpy()]
        prior = {t: r[ix[t]] for t in teams}
    return out


def load_player_box():
    files = sorted((ROOT / "data" / "raw_player").glob("player_box_*.parquet"))
    cols = ["game_id", "season", "athlete_id", "team_id", "minutes", "did_not_play"]
    d = pd.concat([pd.read_parquet(f, columns=cols) for f in files], ignore_index=True)
    d = d[d.season >= 2017]
    d["minutes"] = d.minutes.fillna(0)
    d.loc[d.did_not_play.fillna(False).astype(bool), "minutes"] = 0
    return d


def player_features(g: pd.DataFrame) -> pd.DataFrame:
    """continuity and missing-minutes features per side; NaN where box scores are absent."""
    pb = load_player_box()
    pb = pb.merge(g[["game_id", "start"]], on="game_id")
    has_box = set(pb.game_id)
    # last season minutes per player-team
    last = pb.groupby(["season", "team_id", "athlete_id"]).minutes.sum().reset_index()
    # build per team-season sequences
    pb = pb.merge(g[["game_id", "season"]].rename(columns={"season": "s2"}), on="game_id")
    feat = {}
    for (team, season), tp in pb.groupby(["team_id", "s2"]):
        prev = last[(last.season == season - 1) & (last.team_id == team)].set_index("athlete_id").minutes
        prev_tot = prev.sum()
        order = tp.groupby("game_id").start.first().sort_values()
        seen_players = set(); cum_min: dict = {}; last_played = set(); first = True
        for gid in order.index:
            # features BEFORE this game
            cont = prev[prev.index.isin(seen_players)].sum() / prev_tot if prev_tot > 0 and not first else np.nan
            tot = sum(cum_min.values())
            miss = sum(v for p, v in cum_min.items() if p not in last_played) / tot if tot > 0 else np.nan
            feat[(gid, team)] = (cont, miss)
            # update with this game
            x = tp[tp.game_id == gid]
            played = set(x.athlete_id[x.minutes > 0])
            for p, mnt in zip(x.athlete_id, x.minutes):
                cum_min[p] = cum_min.get(p, 0) + mnt
            seen_players |= played
            last_played = played
            first = False
    out = pd.DataFrame(index=g.index)
    for side in ("home", "away"):
        keys = list(zip(g.game_id, g[f"{side}_id"]))
        vals = [feat.get(k, (np.nan, np.nan)) for k in keys]
        out[f"cont_{side}"] = [v[0] for v in vals]
        out[f"miss_{side}"] = [v[1] for v in vals]
    out["has_box_history"] = g.game_id.isin(has_box).to_numpy()
    return out
