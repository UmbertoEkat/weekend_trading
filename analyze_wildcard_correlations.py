"""
Analyze correlation between Funding Rates, Open Interest, and Price Reversals.
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Constants
PRICE_CSV = "BTCUSDT_5m_updated.csv"
FUNDING_CSV = "BTC_funding_history.csv"
OI_CSV = "BTC_oi_history.csv"

def analyze_wildcards():
    print("Loading data for wildcard analysis...")
    price_df = pd.read_csv(PRICE_CSV, parse_dates=['open_time'])
    funding_df = pd.read_csv(FUNDING_CSV, parse_dates=['time'])
    oi_df = pd.read_csv(OI_CSV, parse_dates=['time'])
    
    # Merge datasets on time (approximate to hour)
    # Price to hourly
    price_h = price_df.set_index('open_time').resample('1h').agg({
        'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last'
    }).dropna()
    
    # Merge OI
    oi_df = oi_df.set_index('time')
    funding_df = funding_df.set_index('time')
    
    merged = pd.merge(price_h, oi_df[['sumOpenInterest']], left_index=True, right_index=True, how='inner')
    merged = pd.merge(merged, funding_df[['fundingRate']], left_index=True, right_index=True, how='left')
    
    # Forward fill funding rate (it only updates every 8h)
    merged['fundingRate'] = merged['fundingRate'].ffill()
    
    # Calculate Changes
    merged['price_chg'] = merged['close'].pct_change()
    merged['oi_chg'] = merged['sumOpenInterest'].pct_change()
    
    # Identify "Deep Dips" (> 1% drop in 1 hour)
    dips = merged[merged['price_chg'] < -0.01].copy()
    
    print(f"\n--- Analysis of {len(dips)} Hourly Dips (>1%) ---")
    
    # Logic 1: Price Drop + OI Drop (Liquidations)
    long_squeeze = dips[dips['oi_chg'] < 0]
    # Success = price higher in 4 hours
    success_rates = []
    for idx, row in long_squeeze.iterrows():
        # Look ahead 4 hours
        future = merged.loc[idx : idx + pd.Timedelta(hours=4)]
        if len(future) > 1:
            success_rates.append(future.iloc[-1]['close'] > row['close'])
            
    if success_rates:
        print(f"Price Drop + OI Drop (Long Liquidation) Recovery Rate: {np.mean(success_rates)*100:.1f}%")
    else:
        print("Not enough 'Long Squeeze' events found in this dataset.")

    # Logic 2: Price Drop + Funding Drop (Sentiment Reset)
    # We check if funding is lower than 1 hour before
    dips['funding_reset'] = dips['fundingRate'] < merged['fundingRate'].shift(1).loc[dips.index]
    reset_dips = dips[dips['funding_reset'] == True]
    
    if not reset_dips.empty:
        print(f"Dips with Funding Reset occurrences: {len(reset_dips)}")
    
    # Visualizing the relationship
    fig = make_subplots(rows=3, cols=1, shared_xaxes=True, 
                        vertical_spacing=0.02, row_heights=[0.5, 0.25, 0.25],
                        subplot_titles=("BTC Price", "Open Interest", "Funding Rate"))
    
    fig.add_trace(go.Scatter(x=merged.index, y=merged['close'], name="Price"), row=1, col=1)
    fig.add_trace(go.Scatter(x=merged.index, y=merged['sumOpenInterest'], name="Open Interest", line=dict(color='orange')), row=2, col=1)
    fig.add_trace(go.Scatter(x=merged.index, y=merged['fundingRate'], name="Funding Rate", line=dict(color='cyan')), row=3, col=1)
    
    fig.update_layout(height=900, title_text="Wild Card Factors: Price vs OI vs Funding", template="plotly_dark")
    fig.write_html("Wildcard_Analysis.html")
    print("\nVisualization saved as Wildcard_Analysis.html")

if __name__ == "__main__":
    analyze_wildcards()
