# Quant Analytics App

A real-time quantitative analytics dashboard that ingests cryptocurrency data from Binance, calculates metrics (Z-score, Spread, Rolling Correlation), and visualizes them using Streamlit.

## Features

- **Real-time Data Ingestion**: Connects to Binance WebSocket for live price updates.
- **Quantitative Metrics**: Calculates Spread, Z-Score, and Rolling Correlations on the fly.
- **Interactive Dashboard**: Built with Streamlit and Plotly for responsive charting.
- **REST & Real-time API**: FastAPI backend serving both REST endpoints and WebSockets.

## Project Structure

- `app.py`: Backend entry point (FastAPI).
- `frontend/`: Streamlit frontend application.
- `ingestion/`: Modules for data ingestion and resampling.
- `api/`: REST and WebSocket API route handlers.
- `config/`: Configuration settings.
- `db/`: Database and caching layer.

## Prerequisites

- Python 3.9+
- [Git](https://git-scm.com/)

## Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/burhanuddinmal/Gem-Quant-app.git
   cd Quant-App
   ```

2. **Create and activate a virtual environment:**

   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Settings can be modified in `config/settings.py`. Key configurations include:

- `BINANCE_WS_URL`: WebSocket URL for Binance data.
- `SYMBOLS`: List of trading pairs to track (e.g., `["btcusdt", "ethusdt"]`).
- `STORAGE_MODE`: Data storage backend reference (`sqlite`, etc.).
- `RESAMPLE_INTERVALS`: Time intervals for data resampling.

## Running the Application

You need to run both the backend and frontend services.

### 1. Start the Backend

The backend handles data ingestion and serves the API.

```bash
python app.py
```

_The server will start on `http://127.0.0.1:8000`._

### 2. Start the Frontend

Open a new terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/streamlit_app.py
```

_The dashboard will open automatically in your browser at `http://localhost:8501`._

## Usage

1. Ensure the backend is running to ingest live data.
2. Open the Streamlit dashboard.
3. Use the sidebar to select symbols, timeframes, and analysis parameters.
4. View real-time charts and metrics updates.
