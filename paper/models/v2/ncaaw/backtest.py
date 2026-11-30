"""Season-by-season walk-forward backtest of the rating and probability model.

For each test season S:
  1. Elo settings: pick the grid point with the lowest log loss over scoring seasons
     FIRST_SCORED .. S-1 (all D-I vs D-I games). Elo is a single forward pass, so every
     pre-game rating already uses only earlier games; tuning uses only earlier seasons.
  2. Probability model: fit the logistic layer on seasons S-CAL_WINDOW .. S-1.
  3. Predict every game in S. Score the target market (mid/low-major, no Illinois).
The latest complete season (HOLDOUT) is excluded from all of this and is scored once
by run_holdout(), which records that it ran.
"""
import itertools, json, time
from pathlib import Path
import numpy as np
import pandas as pd

from .data import load_games, ROOT
from .elo import EloParams, run_elo
from .model import WinProbModel, MarginModel
from . import metrics

RESULTS = ROOT / "results"
FIRST_SCORED = 2010      # 2003-2009 are warm-up; ESPN has no neutral-site flags before 2009
FIRST_TEST = 2013
HOLDOUT = 2026           # 2025-26, the latest complete season
CAL_WINDOW = 5
# First grid (720 points) put the best values on its edges for k, carry, conf_w and
# early_k, so it was extended. Every grid point tried is kept in the cache (trial log).
GRID = {
    "k": [15, 20, 25, 30, 40, 50, 60],
    "hca": [50, 70, 90, 110],
    "carry": [0.5, 0.6, 0.7, 0.8, 0.9],
    "conf_w": [0.0, 0.5, 1.0],
    "early_k": [1.0, 1.5, 2.0, 3.0],
}


def grid_params():
    keys = list(GRID)
    for vals in itertools.product(*GRID.values()):
        yield EloParams(**dict(zip(keys, vals)))


def score_rows(g: pd.DataFrame) -> pd.Series:
    return g.completed & g.both_d1


def run_grid(g: pd.DataFrame, refresh=False) -> pd.DataFrame:
    """Per-season raw-Elo log loss for every grid point. Cached in results/."""
    path = RESULTS / "elo_grid_losses.parquet"
    old = pd.read_parquet(path) if path.exists() and not refresh else None
    have = set() if old is None else set(map(tuple, old[list(GRID)].drop_duplicates().to_numpy()))
    todo = [p for p in grid_params() if tuple(getattr(p, k) for k in GRID) not in have]
    if not todo:
        return old
    rows = []
    m = score_rows(g) & (g.season >= FIRST_SCORED) & (g.season < HOLDOUT)  # holdout never touched here
    y = g.home_win[m].to_numpy(); s = g.season[m].to_numpy(); tgt = g.target[m].to_numpy()
    t0 = time.time()
    for i, p in enumerate(todo):
        pe = np.clip(run_elo(g, p).p_elo[m].to_numpy(), 1e-6, 1 - 1e-6)
        ll = -(y * np.log(pe) + (1 - y) * np.log(1 - pe))
        df = pd.DataFrame({"season": s, "ll": ll, "tgt": tgt})
        a = df.groupby("season").ll.agg(["sum", "size"])
        b = df[df.tgt].groupby("season").ll.agg(["sum", "size"])
        for season in a.index:
            rows.append({**p.as_dict(), "season": season, "ll_sum": a.loc[season, "sum"],
                         "n": a.loc[season, "size"], "ll_sum_target": b.loc[season, "sum"],
                         "n_target": b.loc[season, "size"]})
        if i % 50 == 0:
            print(f"grid {i}: {time.time() - t0:.0f}s", flush=True)
    out = pd.DataFrame(rows)
    if old is not None:
        out = pd.concat([old, out], ignore_index=True)
    RESULTS.mkdir(exist_ok=True)
    out.to_parquet(path, index=False)
    return out


def best_params(grid: pd.DataFrame, before_season: int) -> EloParams:
    keys = list(EloParams().as_dict())
    tr = grid[(grid.season >= FIRST_SCORED) & (grid.season < before_season)]
    for k, v in GRID.items():
        tr = tr[tr[k].isin(v)]
    agg = tr.groupby(list(GRID)).agg(ll=("ll_sum", "sum"), n=("n", "sum"))
    best = (agg.ll / agg.n).idxmin()
    return EloParams(**dict(zip(list(GRID), best)))


_elo_cache: dict = {}


def elo_for(g, p):
    if p not in _elo_cache:
        _elo_cache[p] = run_elo(g, p)
    return _elo_cache[p]


def predict_season(g, grid, season):
    """Out-of-sample predictions for every game in `season`, using only earlier seasons."""
    p = best_params(grid, season)
    elo = elo_for(g, p)
    train = score_rows(g) & (g.season >= season - CAL_WINDOW) & (g.season < season)
    # Logistic layer fitted on non-power games, like the target market. Walk-forward
    # 2013-2025 target log loss: 0.51455 vs 0.51471 fitting on all D-I games (tiny gain,
    # better calibration slope 1.00 vs 0.98). Trial recorded in results/TRIALS.md.
    wp = WinProbModel().fit(elo[train & ~g.any_power], g.home_win[train & ~g.any_power])
    mm = MarginModel().fit(elo[train], g.margin[train])
    rows = g.season == season
    out = g.loc[rows, ["game_id", "season", "start", "home_id", "home_display_name", "away_id",
                       "away_display_name", "neutral_site", "postseason", "completed", "target",
                       "any_power", "any_illinois", "both_d1", "home_win", "margin"]].copy()
    out = out.join(elo.loc[rows, ["elo_home", "elo_away", "elo_diff", "games_home",
                                  "games_away", "p_elo"]])
    out["p_home"] = wp.predict(elo[rows])
    out["pred_margin"] = mm.predict(elo[rows])
    out["margin_sigma"] = mm.sigma
    info = {"season": season, "elo_params": p.as_dict(), "logit_coefs": wp.coefs(),
            "margin_sigma": mm.sigma}
    return out, info


def score(pred: pd.DataFrame, col="p_home", mask=None) -> dict:
    d = pred[pred.completed & pred.both_d1]
    if mask is not None:
        d = d[mask(d)]
    return metrics.summary(d.home_win, d[col])


def walk_forward(refresh_grid=False):
    g = load_games()
    grid = run_grid(g, refresh=refresh_grid)
    preds, infos = [], []
    for s in range(FIRST_TEST, HOLDOUT):
        p, info = predict_season(g, grid, s)
        preds.append(p); infos.append(info)
    pred = pd.concat(preds)
    pred.to_parquet(RESULTS / "walkforward_predictions.parquet", index=False)
    (RESULTS / "walkforward_params.json").write_text(json.dumps(infos, indent=1, default=float))
    return g, grid, pred, infos


def run_holdout(force=False):
    lock = RESULTS / "HOLDOUT_SCORED.json"
    if lock.exists() and not force:
        raise SystemExit(f"Holdout season {HOLDOUT} was already scored on "
                         f"{json.loads(lock.read_text())['scored_at']}. Re-scoring it after "
                         "changing the model turns it into a tuning set. Use --force only "
                         "if you accept that, and say so in any write-up.")
    g = load_games()
    grid = run_grid(g)
    pred, info = predict_season(g, grid, HOLDOUT)
    pred.to_parquet(RESULTS / "holdout_predictions.parquet", index=False)
    lock.write_text(json.dumps({"scored_at": pd.Timestamp.utcnow().isoformat(),
                                "season": HOLDOUT, "info": info}, indent=1, default=float))
    return pred, info
