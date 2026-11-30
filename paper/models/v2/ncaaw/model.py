"""Turn Elo differences into calibrated win probabilities and expected margins.

Win probability: logistic regression on the Elo difference, home court, and an
early-season interaction (ratings are least reliable in a team's first games, so
the model can shrink them then). Fitted only on seasons before the one predicted.

Margin: linear regression on the same features, with a normal error, so spread
markets can be priced when spread odds arrive.
"""
import numpy as np
import pandas as pd
from scipy.stats import norm
from sklearn.linear_model import LogisticRegression, LinearRegression

EARLY_N = 8


def features(elo: pd.DataFrame) -> np.ndarray:
    x = elo.elo_diff.to_numpy() / 400.0
    home = elo.home_court.to_numpy()
    early = np.clip(1 - np.minimum(elo.games_home, elo.games_away).to_numpy() / EARLY_N, 0, 1)
    return np.column_stack([x, home, x * early])


class WinProbModel:
    def __init__(self, C: float = 1e4):
        self.m = LogisticRegression(C=C, max_iter=2000)

    def fit(self, elo, y):
        self.m.fit(features(elo), np.asarray(y).astype(int))
        return self

    def predict(self, elo):
        return self.m.predict_proba(features(elo))[:, 1]

    def coefs(self):
        return dict(zip(["intercept", "elo_diff_per400", "home_court", "elo_x_early"],
                        [float(self.m.intercept_[0]), *map(float, self.m.coef_[0])]))


class MarginModel:
    def fit(self, elo, margin):
        X = features(elo)
        self.m = LinearRegression().fit(X, margin)
        self.sigma = float(np.std(margin - self.m.predict(X), ddof=X.shape[1] + 1))
        return self

    def predict(self, elo):
        return self.m.predict(features(elo))

    def p_cover(self, elo, home_spread):
        """P(home covers), where home_spread is the home line (e.g. -5.5 = home gives 5.5).
        Pushes on whole numbers are ignored (counted as half), fine for a first pass."""
        mu = self.predict(elo)
        return 1 - norm.cdf(-np.asarray(home_spread, float), loc=mu, scale=self.sigma)
