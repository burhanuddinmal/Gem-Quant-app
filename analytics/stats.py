import numpy as np

def compute_zscore(values):
    if len(values) < 5:
        return 0.0

    std = np.std(values)
    if std == 0 or np.isnan(std):
        return 0.0

    return (values[-1] - np.mean(values)) / std
