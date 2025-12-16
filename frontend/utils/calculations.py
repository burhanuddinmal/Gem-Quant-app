import numpy as np
import pandas as pd
import statsmodels.api as sm
import warnings
warnings.filterwarnings(
    "ignore",
    message=".*'S' is deprecated.*|.*'T' is deprecated.*",
    category=FutureWarning,
)

def calculate_spread(series1, series2, method='OLS', hedge_ratio=1.0):
    """
    Calculates the spread between two series.
    
    Args:
        series1 (pd.Series or list): The dependent variable (Y).
        series2 (pd.Series or list): The independent variable (X).
        method (str): 'OLS' or 'Fixed'.
        hedge_ratio (float): Fixed hedge ratio if method is 'Fixed'.
        
    Returns:
        pd.Series: The spread.
        float: The calculated or used hedge ratio.
    """
    s1 = np.array(series1)
    s2 = np.array(series2)
    
    if len(s1) != len(s2):
        # Basic alignment by length (assuming sorted same timeframe)
        l = min(len(s1), len(s2))
        s1 = s1[-l:]
        s2 = s2[-l:]
    
    if method == 'OLS':
        # Add constant for OLS intercept
        X = sm.add_constant(s2)
        model = sm.OLS(s1, X).fit()
        calculated_ratio = model.params[1]
        spread = model.resid
        return pd.Series(spread), calculated_ratio
    else:
        # Fixed hedge ratio
        spread = s1 - (hedge_ratio * s2)
        return pd.Series(spread), hedge_ratio

def calculate_zscore(spread_series, window=20):
    """
    Calculates the rolling Z-Score of the spread.
    
    Args:
        spread_series (pd.Series): The spread series.
        window (int): Rolling window size.
        
    Returns:
        pd.Series: Z-Score series.
    """
    spread = pd.Series(spread_series)
    roll = spread.rolling(window=window)
    mean = roll.mean()
    std = roll.std()
    
    zscore = (spread - mean) / std
    return zscore.fillna(0) # or dropna

def calculate_correlation(series1, series2, window=20):
    """
    Calculates rolling correlation.
    """
    s1 = pd.Series(series1)
    s2 = pd.Series(series2)
    return s1.rolling(window=window).corr(s2).fillna(0)
