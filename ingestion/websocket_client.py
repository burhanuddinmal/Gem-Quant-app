import asyncio
import json
import websockets
from config.settings import settings
from ingestion.tick_handler import handle_tick


async def connect_symbol(symbol: str):
    """
    Mirrors:
    wss://fstream.binance.com/ws/{symbol}@trade
    """
    url = f"{settings.BINANCE_FUTURES_WS}/{symbol}@trade"
    print(f"[WS] Connecting to {url}")

    async with websockets.connect(url, ping_interval=20) as ws:
        async for message in ws:
            try:
                data = json.loads(message)

                # HTML: if (j.e === 'trade')
                if data.get("e") == "trade":
                    await handle_tick(data)

            except Exception as e:
                print(f"[WS][{symbol}] parse error:", e)


async def ws_main():
    tasks = [connect_symbol(sym) for sym in settings.SYMBOLS]
    await asyncio.gather(*tasks)


def start_ws_ingestion():
    """
    Called from FastAPI startup.
    """
    loop = asyncio.get_event_loop()
    loop.create_task(ws_main())
