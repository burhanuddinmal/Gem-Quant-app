from collections import defaultdict

# candles[symbol][timeframe] = list of candle dicts
candles = defaultdict(lambda: defaultdict(list))
