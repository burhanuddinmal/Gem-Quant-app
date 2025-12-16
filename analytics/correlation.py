import numpy as np

def rolling_corr(x, y, window=50):
    if len(x) < window:
        return 0.0
    return np.corrcoef(x[-window:], y[-window:])[0][1]
