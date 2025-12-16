from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from api.rest import router as rest_router
from api.websocket import router as ws_router
from ingestion.websocket_client import start_ws_ingestion

app = FastAPI(title="Quant Analytics App")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(rest_router)
app.include_router(ws_router)

@app.on_event("startup")
async def startup_event():
    print("Starting Binance WebSocket ingestion...")
    start_ws_ingestion()  # Fire and forget

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app:app",
        host="127.0.0.1",   # localhost
        port=8000,
        reload=True
    )

