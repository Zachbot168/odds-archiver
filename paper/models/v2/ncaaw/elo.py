"""Elo ratings for NCAA women's basketball.

One pass over every game in date order. Each game's pre-game ratings are recorded
before the result is used, so every prediction uses only earlier results.

Structure follows FiveThirtyEight's basketball Elo (K, margin-of-victory multiplier
with autocorrelation damping, home-court points, carryover toward a mean between
seasons), with two college changes:
  * carryover regresses toward a blend of the team's conference mean and the
    overall mean, because conference strength persists while rosters churn;
  * new D-I teams and non-D-I opponents start at their own (tuned) ratings.
"""
from dataclasses import dataclass, asdict
import math
import numpy as np
import pandas as pd

MEAN = 1500.0


@dataclass(frozen=True)
class EloParams:
    k: float = 20.0            # base step size
    hca: float = 70.0          # home-court advantage in Elo points (0 at neutral sites)
    carry: float = 0.70        # share of a team's deviation kept between seasons
    conf_w: float = 0.5        # carryover target: conf_w * conference mean + (1-conf_w) * 1500
    mov_exp: float = 0.8       # margin-of-victory exponent
    new_d1: float = 1300.0     # first rating for a team new to D-I
    non_d1: float = 1050.0     # first rating for a non-D-I opponent
    early_k: float = 1.0       # extra K multiplier in a team's first games of a season
    early_n: int = 8           # games over which the early boost fades to zero

    def as_dict(self):
        return asdict(self)


def expected(diff: float) -> float:
    return 1.0 / (1.0 + 10.0 ** (-diff / 400.0))


def run_elo(games: pd.DataFrame, p: EloParams, return_ratings: bool = False):
    """Return a frame aligned with `games` holding pre-game ratings and probabilities.

    `games` must be sorted by start time and have: season, home_id, away_id,
    home_conference_id, away_conference_id, home_d1, away_d1, neutral_site,
    completed, margin.
    Games not completed (future, cancelled) get predictions but no update.
    """
    n = len(games)
    season = games.season.to_numpy()
    hid = games.home_id.to_numpy(); aid = games.away_id.to_numpy()
    hconf = games.home_conference_id.to_numpy(dtype=float)
    aconf = games.away_conference_id.to_numpy(dtype=float)
    hd1 = games.home_d1.to_numpy(); ad1 = games.away_d1.to_numpy()
    neutral = games.neutral_site.to_numpy()
    done = games.completed.to_numpy()
    margin = games.margin.to_numpy(dtype=float)

    season_conf = _season_conferences(hid, aid, hconf, aconf, season)
    rating: dict[int, float] = {}
    team_season: dict[int, int] = {}      # last season each team played
    played: dict[int, int] = {}           # games played this season
    conf_of: dict[int, float] = {}        # current conference id
    out_h = np.empty(n); out_a = np.empty(n)
    out_gh = np.empty(n, dtype=int); out_ga = np.empty(n, dtype=int)

    cur = None
    for i in range(n):
        s = season[i]
        if s != cur:
            # Season rollover: regress every rated team toward its conference/overall mean,
            # using conference membership for the new season where known.
            cur = s
            conf_of.update(season_conf.get(s, {}))
            if rating:
                by_conf: dict[float, list] = {}
                for t, r in rating.items():
                    c = conf_of.get(t)
                    if c is not None and not math.isnan(c):
                        by_conf.setdefault(c, []).append(r)
                conf_mean = {c: float(np.mean(v)) for c, v in by_conf.items()}
                for t, r in rating.items():
                    c = conf_of.get(t)
                    target = MEAN
                    if c is not None and not math.isnan(c) and c in conf_mean:
                        target = p.conf_w * conf_mean[c] + (1 - p.conf_w) * MEAN
                    elif c is None or math.isnan(c):
                        target = r  # non-D-I opponents: no regression
                    rating[t] = target + p.carry * (r - target)
            played = {}

        h, a = hid[i], aid[i]
        if h not in rating:
            rating[h] = p.new_d1 if hd1[i] else p.non_d1
        if a not in rating:
            rating[a] = p.new_d1 if ad1[i] else p.non_d1
        rh, ra = rating[h], rating[a]
        out_h[i] = rh; out_a[i] = ra
        gh = played.get(h, 0); ga = played.get(a, 0)
        out_gh[i] = gh; out_ga[i] = ga
        if not done[i]:
            continue
        hca = 0.0 if neutral[i] else p.hca
        diff = rh + hca - ra
        e = expected(diff)
        mov = margin[i]
        win = 1.0 if mov > 0 else 0.0
        win_diff = diff if mov > 0 else -diff          # winner's pre-game edge
        mult = (abs(mov) + 3.0) ** p.mov_exp / (7.5 + 0.006 * max(win_diff, -400))
        kh = p.k * (1 + (p.early_k - 1) * max(0.0, 1 - gh / p.early_n))
        ka = p.k * (1 + (p.early_k - 1) * max(0.0, 1 - ga / p.early_n))
        delta = mult * (win - e)
        rating[h] = rh + kh * delta
        rating[a] = ra - ka * delta
        played[h] = gh + 1; played[a] = ga + 1

    hca_v = np.where(neutral, 0.0, p.hca)
    res = pd.DataFrame({
        "elo_home": out_h, "elo_away": out_a,
        "elo_diff": out_h - out_a,              # without home court
        "home_court": (~neutral).astype(float),
        "games_home": out_gh, "games_away": out_ga,
    }, index=games.index)
    res["p_elo"] = 1.0 / (1.0 + 10.0 ** (-(res.elo_diff + hca_v) / 400.0))
    if return_ratings:
        return res, pd.Series(rating, name="elo")
    return res


def _season_conferences(hid, aid, hconf, aconf, season):
    """{season: {team_id: conference_id}} for D-I teams."""
    out: dict = {}
    for ids, confs in ((hid, hconf), (aid, aconf)):
        for s, t, c in zip(season, ids, confs):
            if not math.isnan(c):
                out.setdefault(s, {})[t] = c
    return out


def final_ratings(games: pd.DataFrame, p: EloParams) -> pd.Series:
    """Rating of every team after all completed games (for daily predictions)."""
    return run_elo(games, p, return_ratings=True)[1]
