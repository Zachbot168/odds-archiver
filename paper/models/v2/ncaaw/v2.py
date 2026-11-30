"""Model v2: v1's Elo plus a margin (Massey) rating, roster continuity and an
availability proxy, combined in the logistic layer. Chosen on walk-forward 2019-2025
(results/TRIALS.md, v2 section). v1 code is untouched.

Features added to v1's [elo_diff, home, elo_diff*early]:
  massey/10                    ridge margin rating difference (lam 3, prior = last season)
  (cont_h-cont_a)*early, (cont_h-cont_a)   returning-minutes share, players seen so far
  miss_h - miss_a              share of season minutes not playing in last game
"""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

from . import backtest as bt, features as F
from .model import features as base_features

VERSION = "v2"
SETS = ["massey", "cont", "miss"]
MIN_TRAIN = 2018          # player features exist from 2017-18
ROOT = Path(__file__).resolve().parents[1]
FEAT = ROOT / "data" / "features_v2.parquet"


def build_features(g, refresh=False):
    if FEAT.exists() and not refresh:
        f = pd.read_parquet(FEAT)
        if len(f) == len(g):
            return f.set_axis(g.index)
    f = F.rest_features(g)
    f["massey"] = F.massey_features(g)
    f = f.join(F.player_features(g))
    f.reset_index(drop=True).to_parquet(FEAT)
    return f


def design(elo, f):
    early = np.clip(1 - np.minimum(elo.games_home, elo.games_away).to_numpy() / 8, 0, 1)
    c = (f.cont_home.fillna(0.55) - f.cont_away.fillna(0.55)).to_numpy()
    m = (f.miss_home.fillna(0.067) - f.miss_away.fillna(0.067)).to_numpy()
    return np.column_stack([base_features(elo), f.massey.fillna(0).to_numpy() / 10,
                            c * early, c, m])


def fit_predict(g, grid, f, season, rows=None):
    """Probabilities for `rows` (default: every game of `season`) using only earlier seasons."""
    prm = bt.best_params(grid, season)
    elo = bt.elo_for(g, prm)
    tr = bt.score_rows(g) & ~g.any_power & (g.season >= max(season - bt.CAL_WINDOW, MIN_TRAIN)) & \
        (g.season < season)
    m = LogisticRegression(C=1e4, max_iter=3000).fit(design(elo[tr], f[tr]), g.home_win[tr])
    if rows is None:
        rows = g.season == season
    return pd.Series(m.predict_proba(design(elo[rows], f[rows]))[:, 1], index=g.index[rows]), elo
