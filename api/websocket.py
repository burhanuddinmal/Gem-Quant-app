from fastapi import APIRouter, WebSocket
from db.state_cache import last_analytics
import asyncio

router = APIRouter()

@router.websocket("/ws/analytics")
async def analytics_socket(ws: WebSocket):
    await ws.accept()
    while True:
        await ws.send_json(last_analytics)
        await asyncio.sleep(0.5)
