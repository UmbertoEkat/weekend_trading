"""
Correlation Analysis: BTCUSDT vs PAXGUSDT on Weekends.
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go

# Constants
BTC_CSV = "../trading_patterns_BTC/BTCUSDT_5m_futures.csv"
PAXG_CSV = "../../PAXGUSDT_5m_futures.csv"

def analyze_correlation():
    print("Loading data for correlation analysis...")
    btc = pd.read_csv(BTC_CSV)
    paxg = pd.read_csv(PAXG_CSV)
    
    btc['open_time'] = pd.to_datetime(btc['open_time'])
    paxg['open_time'] = pd.to_datetime(paxg['open_time'])
    
    # Merge on time
    df = pd.merge(btc[['open_time', 'close']], paxg[['open_time', 'close']], on='open_time', suffixes=('_BTC', '_PAXG'))
    df['day'] = df['open_time'].dt.day_name()
    
    # Filter for Weekends
    weekend_df = df[df['day'].isin(['Saturday', 'Sunday'])].copy()
    
    # Calculate Returns
    weekend_df['Ret_BTC'] = weekend_df['close_BTC'].pct_change()
    weekend_df['Ret_PAXG'] = weekend_df['close_PAXG'].pct_change()
    weekend_df = weekend_df.dropna()
    
    # 1. Overall Weekend Correlation
    overall_corr = weekend_df['Ret_BTC'].corr(weekend_df['Ret_PAXG'])
    print(f"\nOverall Weekend Pearson Correlation: {overall_corr:.4f}")
    
    # 2. Rolling Correlation (12 bars = 1 hour)
    weekend_df['corr_1h'] = weekend_df['Ret_BTC'].rolling(window=12).corr(weekend_df['Ret_PAXG'])
    
    print(f"Avg 1-hour Rolling Corr: {weekend_df['corr_1h'].mean():.4f}")
    print(f"Max Positive Corr:       {weekend_df['corr_1h'].max():.4f}")
    print(f"Max Negative Corr:       {weekend_df['corr_1h'].min():.4f}")

    # 3. Visualization
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=weekend_df['open_time'], y=weekend_df['corr_1h'], name="1H Rolling Correlation", line=dict(color='cyan')))
    fig.add_hline(y=0, line_dash="dash", line_color="white")
    
    fig.update_layout(
        title="BTC vs PAXG Weekend Correlation (1-Hour Rolling)",
        xaxis_title="Time",
        yaxis_title="Correlation Coefficient",
        template="plotly_dark",
        yaxis=dict(range=[-1, 1])
    )
    
    fig.write_html("BTC_PAXG_weekend_correlation.html")
    print("Chart saved as BTC_PAXG_weekend_correlation.html")

if __name__ == "__main__":
    analyze_correlation()
