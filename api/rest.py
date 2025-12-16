from fastapi import APIRouter
from db.state_cache import last_analytics
from db.candle_cache import candles

router = APIRouter(prefix="/api")

@router.get("/analytics/{symbol}")
def get_latest_analytics(symbol: str):
    return last_analytics.get(symbol.lower(), {})


@router.get("/candles/{symbol}/{timeframe}")
def get_candles(symbol: str, timeframe: str):
    return candles[symbol.lower()].get(timeframe, [])
