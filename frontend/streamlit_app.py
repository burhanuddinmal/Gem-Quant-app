import time
from time import sleep
import streamlit as st
import requests
import pandas as pd
from components.charts import price_chart, spread_chart, zscore_chart, correlation_chart
from utils.calculations import calculate_spread, calculate_zscore, calculate_correlation

BACKEND = "http://127.0.0.1:8000"

st.set_page_config(layout="wide")
st.title("📊 Quant Analytics Dashboard")

# --- Controls ---
with st.expander("Settings", expanded=True):
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        symbol1 = st.selectbox("Symbol 1", ["btcusdt", "ethusdt", "solusdt"], index=0)
    with c2:
        symbol2 = st.selectbox("Symbol 2", ["btcusdt", "ethusdt", "solusdt"], index=1)
    with c3:
        timeframe = st.selectbox("Timeframe", ["1s", "1m", "5m"], index=1)
    with c4:
        window = st.number_input("Rolling Window", min_value=5, value=20)
    
    c5, c6 = st.columns(2)
    with c5:
        reg_type = st.selectbox("Regression Type", ["OLS", "Hedge Ratio=1"])
    with c6:
        # Live Mode
        live_mode = st.checkbox("Live Data Feed", value=False)
        
    st.divider()
    
    # --- Alerts Config ---
    ac1, ac2 = st.columns(2)
    with ac1:
        alert_threshold = st.number_input("Z-Score Alert Threshold (+/-)", value=2.0, step=0.1)
    with ac2:
        enable_alerts = st.checkbox("Enable Alerts", value=True)

# --- Data Fetching ---
def get_candles(sym, tf):
    try:
        resp = requests.get(f"{BACKEND}/api/candles/{sym}/{tf}", timeout=2)
        if resp.status_code == 200:
            return resp.json()
    except Exception:
        pass
    return []

candles1 = get_candles(symbol1, timeframe)
candles2 = get_candles(symbol2, timeframe)

# --- Charts Row 1: Prices ---
col_p1, col_p2 = st.columns(2)
with col_p1:
    st.plotly_chart(price_chart(candles1, f"{symbol1.upper()}"), use_container_width=True)
with col_p2:
    st.plotly_chart(price_chart(candles2, f"{symbol2.upper()}"), use_container_width=True)

# --- Calculations & Analytics ---
if candles1 and candles2:
    df1 = pd.DataFrame(candles1).set_index("ts")['close']
    df2 = pd.DataFrame(candles2).set_index("ts")['close']
    
    # Align data
    df = pd.concat([df1, df2], axis=1, join="inner").dropna()
    df.columns = ["s1", "s2"]
    
    # Analytics
    method = "OLS" if reg_type == "OLS" else "Fixed"
    spread, ratio = calculate_spread(df["s1"], df["s2"], method=method)
    zscore = calculate_zscore(spread, window=int(window))
    correlation = calculate_correlation(df["s1"], df["s2"], window=int(window))
    
    # --- Alerts Logic ---
    if enable_alerts:
        last_z = zscore.iloc[-1]
        if abs(last_z) > alert_threshold:
            st.toast(f"🚨 Z-Score Alert! Value: {last_z:.2f} exceeds +/- {alert_threshold}", icon="⚠️")

    # Stats Panel
    st.markdown("### Summary Statistics")
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    kpi1.metric("Hedge Ratio", f"{ratio:.4f}")
    kpi2.metric("Spread Mean", f"{spread.mean():.4f}")
    kpi3.metric("Current Z-Score", f"{zscore.iloc[-1]:.2f}")
    kpi4.metric("Correlation (Last)", f"{correlation.iloc[-1]:.2f}")

    # Charts
    st.plotly_chart(spread_chart(spread, f"Spread ({reg_type})"), use_container_width=True)
    st.plotly_chart(zscore_chart(zscore, f"Z-Score (Window={window})"), use_container_width=True)
    st.plotly_chart(correlation_chart(correlation, f"Rolling Correlation (Window={window})"), use_container_width=True)
    
    # --- Export ---
    st.markdown("### Export Data")
    ec1, ec2 = st.columns(2)
    with ec1:
        # Prepare combined DF for download
        export_df = df.copy()
        export_df["spread"] = spread
        export_df["zscore"] = zscore
        csv = export_df.to_csv().encode('utf-8')
        st.download_button(
            label="Download OHLC & Analytics (CSV)",
            data=csv,
            file_name=f"quant_data_{symbol1}_{symbol2}.csv",
            mime="text/csv",
        )
    
else:
    st.warning("Waiting for data to calculate analytics...")
    st.plotly_chart(spread_chart([], "Spread"), use_container_width=True)


if live_mode:
    time.sleep(1)
    st.rerun()

