from analytics.stats import compute_zscore
from db.state_cache import last_analytics


async def process_live_analytics(symbol, ticks):
    prices = [t["price"] for t in ticks]

    if len(prices) < 10:
        return

    last_analytics[symbol] = {
        "last_price": prices[-1],
        "mean_price": sum(prices) / len(prices),
        "zscore": compute_zscore(prices),
        "tick_count": len(prices),
    }
