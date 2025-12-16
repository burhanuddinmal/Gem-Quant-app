import numpy as np
import statsmodels.api as sm

def compute_hedge_ratio(series_x, series_y):
    try:
        x = sm.add_constant(series_x)
        model = sm.OLS(series_y, x).fit()
        return model.params[1]
    except:
        return 1
