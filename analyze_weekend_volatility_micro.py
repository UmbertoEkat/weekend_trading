"""
Micro-Time Analysis of Weekend Volatility.
Analyzes volatility duration, direction, and specific Black Swan events.
Uses 15-minute buckets for higher resolution.
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Constants
BTC_CSV = "BTCUSDT_5m_updated.csv"
PAXG_CSV = "PAXGUSDT_5m_updated.csv"

def analyze_micro_volatility(path, label):
    print(f"\n--- {label} MICRO-TIME VOLATILITY ANALYSIS ---")
    df = pd.read_csv(path, parse_dates=['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    
    # Filter for Weekends
    df = df[df['day'].isin(['Saturday', 'Sunday'])].copy()
    
    # 1. Resample to 15-minute buckets
    df_15m = df.set_index('open_time').resample('15min').agg({
        'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last', 'volume': 'sum'
    }).dropna()
    
    df_15m['range_pct'] = (df_15m['high'] - df_15m['low']) / df_15m['low'] * 100
    df_15m['hour_min'] = df_15m.index.strftime('%H:%M')
    
    # 2. Avg Volatility by 15-min bucket
    avg_vol = df_15m.groupby('hour_min')['range_pct'].mean()
    
    # 3. Peak Volatility Buckets
    top_buckets = avg_vol.sort_values(ascending=False).head(5)
    print(f"Top 5 Volatile 15-min Buckets (PHT):")
    print(top_buckets)

    # 4. Directional Bias of High Volatility (When it moves, which way?)
    # Define "High Volatility" as range > 2x average
    threshold = df_15m['range_pct'].mean() * 2
    high_vol_events = df_15m[df_15m['range_pct'] > threshold].copy()
    high_vol_events['dir'] = np.where(high_vol_events['close'] > high_vol_events['open'], 'UP', 'DOWN')
    
    up_prob = (high_vol_events['dir'] == 'UP').mean() * 100
    print(f"\nDirectional Bias during high volatility: {up_prob:.1f}% UP")

    # 5. Black Swan Detection (> 3 Std Dev)
    std_val = df_15m['range_pct'].std()
    mean_val = df_15m['range_pct'].mean()
    black_swans = df_15m[df_15m['range_pct'] > mean_val + 4 * std_val].copy() # 4SD for true extremes
    
    print(f"\nFound {len(black_swans)} 'Black Swan' events (>4 SD):")
    if not black_swans.empty:
        print(black_swans[['range_pct', 'close']].tail(5))

    # 6. Duration Analysis: How long do spikes last?
    # Count consecutive 15m bars of above-avg volatility
    df_15m['is_volatile'] = df_15m['range_pct'] > df_15m['range_pct'].mean()
    # Simple streak counter
    streaks = (df_15m['is_volatile'] != df_15m['is_volatile'].shift()).cumsum()
    streak_lengths = df_15m.groupby(streaks).size()
    avg_streak = streak_lengths[df_15m.groupby(streaks)['is_volatile'].first()].mean()
    
    print(f"\nAvg duration of elevated volatility: {avg_streak * 15:.1f} minutes")

    return avg_vol, black_swans

def main():
    btc_vol, btc_swans = analyze_micro_volatility(BTC_CSV, "BTC")
    paxg_vol, paxg_swans = analyze_micro_volatility(PAXG_CSV, "PAXG")
    
    # Visualizing 15-min Volatility Heatmap
    fig = make_subplots(rows=2, cols=1, subplot_titles=("BTC 15m Volatility Profile", "PAXG 15m Volatility Profile"))
    fig.add_trace(go.Bar(x=btc_vol.index, y=btc_vol.values, name="BTC", marker_color='orange'), row=1, col=1)
    fig.add_trace(go.Bar(x=paxg_vol.index, y=paxg_vol.values, name="PAXG", marker_color='gold'), row=2, col=1)
    
    fig.update_layout(height=800, title_text="Weekend Volatility by 15-Minute Buckets (PHT)", template="plotly_dark")
    fig.write_html("Micro_Volatility_Analysis.html")
    print("\nVisualization saved as Micro_Volatility_Analysis.html")

if __name__ == "__main__":
    main()
