"""Model v2 for paper trading, frozen 2026-11-30 (ncaaw-model MODEL_VERSIONS.md).

v1's Elo plus a margin (Massey) rating, roster continuity and a missing-minutes proxy in
the logistic layer. Code in ncaaw/ is a copy of ncaaw-model's ncaaw/ as of 2026-11-30;
the logistic coefficients in v2.json were fitted once (2021-22 to 2025-26 non-power
games, the same window predict_upcoming_v2.py uses) and are never refit here.

Same interface as v1: prepare(cache_dir, now) downloads what it needs, then
predict(raw_dir, espn_patch) returns one row per game with p_home.

Speed: player features are computed on the current and previous season only. For
current-season games that gives exactly the same values as the full history (checked
2026-11-30), because continuity only looks one season back.
"""
import json
import sys
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
# each version ships its own ncaaw package: drop any other version's copy first
for _m in [m for m in sys.modules if m == "ncaaw" or m.startswith("ncaaw.")]:
    del sys.modules[_m]
sys.path.insert(0, str(HERE))
from ncaaw import features as F  # noqa: E402
from ncaaw import v2 as V  # noqa: E402
from ncaaw.data import build_games  # noqa: E402
from ncaaw.elo import EloParams, run_elo  # noqa: E402

VERSION = "v2"
CFG = json.loads((HERE / "v2.json").read_text())
BOX = ("https://github.com/sportsdataverse/sportsdataverse-data/releases/download/"
       "espn_womens_college_basketball_player_boxscores/player_box_{}.parquet")
_cache = {"dir": None}


def _season(now):
    return now.year + 1 if now.month >= 7 else now.year


def prepare(cache_dir, now, fetch=None):
    """Player box scores for last season (once) and this season (every run)."""
    d = Path(cache_dir) / "v2root" / "data" / "raw_player"
    d.mkdir(parents=True, exist_ok=True)
    cur = _season(now)
    for y in (cur - 1, cur):
        dest = d / f"player_box_{y}.parquet"
        if y == cur or not dest.exists():
            if fetch:
                fetch(BOX.format(y), dest)     # paper_trade.fetch_file: retries, keeps cache
            else:
                urllib.request.urlretrieve(BOX.format(y), dest)
    _cache["dir"] = Path(cache_dir) / "v2root"


# copied from v1/predict.py (same ESPN result patch)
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
    F.ROOT = _cache["dir"] or (Path(raw_dir).parent / "v2root")
    cur = int(g.season.max())
    f = pd.DataFrame(index=g.index)
    f["massey"] = F.massey_features(g)
    pf = F.player_features(g[g.season >= cur - 1])
    f = f.join(pf[["cont_home", "cont_away", "miss_home", "miss_away"]])
    X = V.design(elo, f)
    z = CFG["intercept"] + X @ np.array(CFG["coef"])
    return pd.DataFrame({
        "game_id": g.game_id, "start": g.start, "season": g.season,
        "home_id": g.home_id, "away_id": g.away_id,
        "home_name": g.home_display_name, "away_name": g.away_display_name,
        "status": g.status_type_name, "completed": g.completed, "target": g.target,
        "home_win": np.where(g.completed, g.home_win, np.nan),
        "p_home": 1 / (1 + np.exp(-z)),
    })
