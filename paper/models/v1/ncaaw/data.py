"""Load ESPN/wehoop schedules into one clean table of games.

Source: sportsdataverse release files
https://github.com/sportsdataverse/sportsdataverse-data/releases/tag/espn_womens_college_basketball_schedules
Download with scripts/download_results.py. Seasons are named by the year they end
(season 2026 = 2025-26).
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CACHE = ROOT / "data" / "games.parquet"

# ESPN conference ids. Power conferences get the most betting attention and are
# outside the target market (mid- and low-major games).
POWER_CONFS = {2: "ACC", 4: "Big East", 7: "Big Ten", 8: "Big 12", 23: "SEC"}
PAC12 = 21  # power conference through 2023-24 (season 2024), not after

# Illinois law bars licensed books from taking bets on Illinois college teams.
# These games stay in the ratings (results are information) but are never bet.
ILLINOIS_TEAM_IDS = {
    71: "Bradley", 77: "Northwestern", 79: "Southern Illinois", 82: "UIC",
    305: "DePaul", 356: "Illinois", 2130: "Chicago State", 2197: "Eastern Illinois",
    2287: "Illinois State", 2350: "Loyola Chicago", 2459: "Northern Illinois",
    2565: "SIU Edwardsville", 2710: "Western Illinois",
}

COLS = ["game_id", "season", "season_type", "type_abbreviation", "start_date", "neutral_site",
        "status_type_name", "status_type_completed", "conference_competition", "notes_headline",
        "home_id", "home_location", "home_display_name", "home_score", "home_conference_id",
        "away_id", "away_location", "away_display_name", "away_score", "away_conference_id",
        "venue_address_state"]


def _is_power(conf, season):
    conf = conf.astype("float")
    p = conf.isin(list(POWER_CONFS))
    return p | ((conf == PAC12) & (season <= 2024))


def build_games(raw_dir: Path = RAW) -> pd.DataFrame:
    files = sorted(raw_dir.glob("wbb_schedule_*.parquet"))
    if not files:
        raise FileNotFoundError(f"no schedule files in {raw_dir}; run scripts/download_results.py")
    df = pd.concat([pd.read_parquet(f, columns=COLS) for f in files], ignore_index=True)
    df = df.drop_duplicates("game_id", keep="last")
    df["start"] = pd.to_datetime(df.start_date, utc=True)
    df = df.drop(columns="start_date")
    for side in ("home", "away"):
        df[f"{side}_id"] = df[f"{side}_id"].astype("int64")
        df[f"{side}_score"] = pd.to_numeric(df[f"{side}_score"], errors="coerce")
        df[f"{side}_d1"] = df[f"{side}_conference_id"].notna()
        df[f"{side}_power"] = _is_power(df[f"{side}_conference_id"], df.season)
        df[f"{side}_illinois"] = df[f"{side}_id"].isin(list(ILLINOIS_TEAM_IDS))
    df["neutral_site"] = df.neutral_site.fillna(False).astype(bool)
    df["completed"] = (df.status_type_name == "STATUS_FINAL") & df.home_score.notna() & \
        df.away_score.notna() & (df.home_score != df.away_score)
    df["both_d1"] = df.home_d1 & df.away_d1
    df["any_power"] = df.home_power | df.away_power
    df["any_illinois"] = df.home_illinois | df.away_illinois
    # Target market: D-I vs D-I, neither team in a power conference, no Illinois school.
    df["target"] = df.both_d1 & ~df.any_power & ~df.any_illinois
    df["postseason"] = df.season_type == 3
    df["margin"] = df.home_score - df.away_score
    df["home_win"] = (df.margin > 0).astype(float)
    df = df.sort_values(["start", "game_id"]).reset_index(drop=True)
    return df


def load_games(refresh: bool = False) -> pd.DataFrame:
    if CACHE.exists() and not refresh:
        newest = max(f.stat().st_mtime for f in RAW.glob("wbb_schedule_*.parquet"))
        if CACHE.stat().st_mtime >= newest:
            return pd.read_parquet(CACHE)
    df = build_games()
    df.to_parquet(CACHE, index=False)
    return df
