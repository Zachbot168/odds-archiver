"""Scoring rules and calibration checks for win probabilities."""
import numpy as np
import pandas as pd

EPS = 1e-6


def log_loss(y, p):
    p = np.clip(np.asarray(p, float), EPS, 1 - EPS); y = np.asarray(y, float)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def brier(y, p):
    return float(np.mean((np.asarray(p, float) - np.asarray(y, float)) ** 2))


def accuracy(y, p):
    return float(np.mean((np.asarray(p) > 0.5) == (np.asarray(y) > 0.5)))


def calibration_table(y, p, bins=10):
    """Reliability table: games, mean predicted, observed rate, and a 95% interval."""
    df = pd.DataFrame({"y": np.asarray(y, float), "p": np.asarray(p, float)})
    df["bin"] = pd.cut(df.p, np.linspace(0, 1, bins + 1), include_lowest=True)
    t = df.groupby("bin", observed=True).agg(games=("y", "size"), predicted=("p", "mean"),
                                             observed=("y", "mean"))
    se = np.sqrt(t.predicted * (1 - t.predicted) / t.games)
    t["lo95"] = t.predicted - 1.96 * se
    t["hi95"] = t.predicted + 1.96 * se
    t["inside"] = (t.observed >= t.lo95) & (t.observed <= t.hi95)
    return t


def ece(y, p, bins=10):
    t = calibration_table(y, p, bins)
    return float((t.games * (t.observed - t.predicted).abs()).sum() / t.games.sum())


def calibration_fit(y, p):
    """Regress outcome on logit(p). Perfect calibration: intercept 0, slope 1.
    Slope < 1 means the model is overconfident."""
    from sklearn.linear_model import LogisticRegression
    p = np.clip(np.asarray(p, float), EPS, 1 - EPS)
    x = np.log(p / (1 - p)).reshape(-1, 1)
    m = LogisticRegression(C=1e6, max_iter=1000).fit(x, np.asarray(y).astype(int))
    return float(m.intercept_[0]), float(m.coef_[0][0])


def summary(y, p):
    a, b = calibration_fit(y, p)
    return {"games": int(len(y)), "log_loss": log_loss(y, p), "brier": brier(y, p),
            "accuracy": accuracy(y, p), "ece": ece(y, p), "calib_intercept": a, "calib_slope": b}
