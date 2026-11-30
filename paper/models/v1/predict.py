"""Model v1 for paper trading: Elo + logistic layer, settings frozen on 2026-11-30.

Interface every model version must keep (paper_trade.py only calls this):

    predict(raw_dir, espn_patch) -> DataFrame with one row per game:
        game_id, start, season, home_id, away_id, home_name, away_name,
        status, completed, target, home_win, p_home

raw_dir holds the sportsdataverse wbb_schedule_<season>.parquet files.
espn_patch (may be empty) has game_id, start, status, home_score, away_score from
ESPN's live scoreboard, used to fill results the release file hasn't caught up on.
Nothing is refit here: Elo settings and the logistic coefficients come from v1.json.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
# each version ships its own ncaaw package: drop any other version's copy first
for _m in [m for m in sys.modules if m == "ncaaw" or m.startswith("ncaaw.")]:
    del sys.modules[_m]
sys.path.insert(0, str(HERE))
from ncaaw.data import build_games  # noqa: E402
from ncaaw.elo import EloParams, run_elo  # noqa: E402
from ncaaw.model import features  # noqa: E402

VERSION = "v1"
CFG = json.loads((HERE / "v1.json").read_text())


def _apply_patch(g: pd.DataFrame, patch: pd.DataFrame) -> pd.DataFrame:
    if patch is None or patch.empty:
        return g
    p = patch.drop_duplicates("game_id", keep="last").set_index("game_id")
    for s in ("home", "away"):
        g[f"{s}_score"] = g[f"{s}_score"].astype(float)
    g["status_type_name"] = g.status_type_name.astype(object)
    idx = g.game_id.isin(p.index)
    gid = g.loc[idx, "game_id"]
    g.loc[idx, "status_type_name"] = p.loc[gid, "status"].to_numpy()
    g.loc[idx, "start"] = pd.to_datetime(p.loc[gid, "start"], utc=True).to_numpy()
    for s in ("home", "away"):
        g.loc[idx, f"{s}_score"] = pd.to_numeric(p.loc[gid, f"{s}_score"], errors="coerce").to_numpy()
    g["completed"] = (g.status_type_name == "STATUS_FINAL") & g.home_score.notna() & \
        g.away_score.notna() & (g.home_score != g.away_score)
    g["margin"] = g.home_score - g.away_score
    g["home_win"] = (g.margin > 0).astype(float)
    return g.sort_values(["start", "game_id"]).reset_index(drop=True)


def predict(raw_dir, espn_patch=None) -> pd.DataFrame:
    g = build_games(Path(raw_dir))
    g["game_id"] = g.game_id.astype("int64")
    g = _apply_patch(g, espn_patch)
    ep = dict(CFG["elo_params"])
    ep["early_n"] = int(ep["early_n"])
    elo = run_elo(g, EloParams(**ep))
    c = CFG["logit_coefs"]
    beta = np.array([c["elo_diff_per400"], c["home_court"], c["elo_x_early"]])
    z = c["intercept"] + features(elo) @ beta
    out = pd.DataFrame({
        "game_id": g.game_id, "start": g.start, "season": g.season,
        "home_id": g.home_id, "away_id": g.away_id,
        "home_name": g.home_display_name, "away_name": g.away_display_name,
        "status": g.status_type_name, "completed": g.completed, "target": g.target,
        "home_win": np.where(g.completed, g.home_win, np.nan),
        "p_home": 1 / (1 + np.exp(-z)),
    })
    return out
