"""
Comparative Weekend Analysis: BTCUSDT vs PAXGUSDT.
Studies volatility, correlation, and peak hours.
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pytz

# Constants
BTC_CSV = "../trading_patterns_BTC/BTCUSDT_5m_futures.csv"
PAXG_CSV = "../../PAXGUSDT_5m_futures.csv"
PH_TIMEZONE = pytz.timezone("Asia/Manila")

def load_and_filter(path, label):
    print(f"Loading {label} data...")
    df = pd.read_csv(path)
    df['open_time'] = pd.to_datetime(df['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    df['hour'] = df['open_time'].dt.hour
    df['date'] = df['open_time'].dt.date
    
    # Filter for Weekends
    weekend_df = df[df['day'].isin(['Saturday', 'Sunday'])].copy()
    return weekend_df

def analyze_comparison():
    btc = load_and_filter(BTC_CSV, "BTC")
    paxg = load_and_filter(PAXG_CSV, "PAXG")
    
    # Ensure they cover the same dates
    common_dates = set(btc['date']).intersection(set(paxg['date']))
    btc = btc[btc['date'].isin(common_dates)]
    paxg = paxg[paxg['date'].isin(common_dates)]
    
    print(f"Analyzing {len(common_dates)} common weekend days...")

    # 1. Volatility (High-Low % per 5m bar)
    btc['range_pct'] = (btc['high'] - btc['low']) / btc['low'] * 100
    paxg['range_pct'] = (paxg['high'] - paxg['low']) / paxg['low'] * 100
    
    btc_hourly_vol = btc.groupby('hour')['range_pct'].mean()
    paxg_hourly_vol = paxg.groupby('hour')['range_pct'].mean()

    # 2. Daily Range Comparison
    btc_daily = btc.groupby(['date', 'day']).apply(lambda x: (x['high'].max() - x['low'].min()) / x['low'].min() * 100, include_groups=False)
    paxg_daily = paxg.groupby(['date', 'day']).apply(lambda x: (x['high'].max() - x['low'].min()) / x['low'].min() * 100, include_groups=False)
    
    print("\n--- VOLATILITY COMPARISON (Daily Range %) ---")
    print(f"BTC  Avg Sat: {btc_daily.xs('Saturday', level=1).mean():.2f}% | Avg Sun: {btc_daily.xs('Sunday', level=1).mean():.2f}%")
    print(f"PAXG Avg Sat: {paxg_daily.xs('Saturday', level=1).mean():.2f}% | Avg Sun: {paxg_daily.xs('Sunday', level=1).mean():.2f}%")

    # 3. Peak Hour Activity
    btc_peak = btc_hourly_vol.idxmax()
    paxg_peak = paxg_hourly_vol.idxmax()
    print(f"\nPeak Volatility Hour (PHT): BTC: {btc_peak:02d}:00 | PAXG: {paxg_peak:02d}:00")

    # 4. Visualization
    fig = make_subplots(rows=2, cols=1, 
                        subplot_titles=("Avg Hourly Volatility (5m Range %)", "Asset Correlation Heatmap (Placeholder)"))

    fig.add_trace(go.Scatter(x=btc_hourly_vol.index, y=btc_hourly_vol.values, name="BTC Volatility", line=dict(color='orange')), row=1, col=1)
    fig.add_trace(go.Scatter(x=paxg_hourly_vol.index, y=paxg_hourly_vol.values, name="PAXG Volatility", line=dict(color='gold')), row=1, col=1)

    fig.update_layout(height=800, title_text="BTC vs PAXG Weekend Comparison (PHT)", template="plotly_dark")
    fig.write_html("BTC_PAXG_weekend_comparison.html")
    print("\nChart saved as BTC_PAXG_weekend_comparison.html")

if __name__ == "__main__":
    analyze_comparison()
