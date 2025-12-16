import numpy as np


def spread(series_x, series_y, hedge_ratio=1.0):
    return np.array(series_y) - hedge_ratio * np.array(series_x)


def zscore(series, window=50):
    if len(series) < window:
        return 0.0

    s = np.array(series[-window:])
    return (s[-1] - s.mean()) / s.std()
