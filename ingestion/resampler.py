import pandas as pd
from datetime import datetime
from db.state_cache import rolling_windows
from db.candle_cache import candles
from analytics.live_engine import process_live_analytics

import warnings
warnings.filterwarnings(
    "ignore",
    message=".*'S' is deprecated.*|.*'T' is deprecated.*",
    category=FutureWarning,
)



TIMEFRAMES_SECONDS = {
    "1s": 1,
    "1m": 60,
    "5m": 300,
}

MAX_CANDLES = 500

def update_candle(symbol: str, tick: dict):
    """
    Incrementally update candles for all timeframes.
    O(1) complexity per tick.
    """
    ts = pd.to_datetime(tick["ts"])
    price = tick["price"]
    size = tick["size"]
    
    for tf, seconds in TIMEFRAMES_SECONDS.items():
        # Calculate bucket start time
        # timestamp // duration * duration
        ts_timestamp = ts.timestamp()
        bucket_start_ts = (ts_timestamp // seconds) * seconds
        bucket_start = pd.Timestamp(bucket_start_ts, unit='s')
        
        candle_list = candles[symbol][tf]
        
        if not candle_list:
            # First candle ever
            new_candle = {
                "ts": bucket_start,
                "open": price,
                "high": price,
                "low": price,
                "close": price,
                "volume": size
            }
            candle_list.append(new_candle)
            continue
            
        last_candle = candle_list[-1]
        
        if last_candle["ts"] == bucket_start:
            # Update existing candle
            last_candle["high"] = max(last_candle["high"], price)
            last_candle["low"] = min(last_candle["low"], price)
            last_candle["close"] = price
            last_candle["volume"] += size
        else:
            # New candle started, append new
            new_candle = {
                "ts": bucket_start,
                "open": price,
                "high": price,
                "low": price,
                "close": price,
                "volume": size
            }
            candle_list.append(new_candle)
            
            # Keep buffer limited
            if len(candle_list) > MAX_CANDLES:
                candle_list.pop(0)


async def push_tick_to_resampler(tick: dict):
    symbol = tick["symbol"]

    if symbol not in rolling_windows:
        rolling_windows[symbol] = []

    rolling_windows[symbol].append(tick)

    # keep rolling buffer bounded
    rolling_windows[symbol] = rolling_windows[symbol][-5000:]

    # 🔹 live analytics (tick based, ~500ms latency)
    await process_live_analytics(symbol, rolling_windows[symbol])

    # 🔹 resampling (incremental)
    update_candle(symbol, tick)
