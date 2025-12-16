import os

class Settings:
    BINANCE_WS_URL = "wss://stream.binance.com:9443/ws"
    RESAMPLE_INTERVALS = ["1s", "1m", "5m"]

    BINANCE_FUTURES_WS = "wss://fstream.binance.com/ws"
    SYMBOLS = ["btcusdt", "ethusdt"]  # lowercase (important)
    MAX_BUFFER_SIZE = 5000

    STORAGE_MODE = os.getenv("STORAGE_MODE", "sqlite")  # redis/sqlite/postgres

settings = Settings()
