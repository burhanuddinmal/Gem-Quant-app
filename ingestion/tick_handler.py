from datetime import datetime
from ingestion.resampler import push_tick_to_resampler


def normalize_trade(j: dict) -> dict:
    """
    EXACTLY matches HTML normalize():

    {
      symbol: j.s,
      ts: ISO timestamp from j.T || j.E,
      price: Number(j.p),
      size: Number(j.q)
    }
    """
    ts_ms = j.get("T") or j.get("E")
    ts_iso = datetime.utcfromtimestamp(ts_ms / 1000).isoformat()

    return {
        "symbol": j["s"].lower(),
        "ts": ts_iso,
        "price": float(j["p"]),
        "size": float(j["q"]),
    }


async def handle_tick(raw: dict):
    tick = normalize_trade(raw)
    await push_tick_to_resampler(tick)
