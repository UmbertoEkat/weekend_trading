"""
Analyze direction after PAXG weekend volume spikes.
"""

import pandas as pd
import numpy as np

CSV_PATH = "PAXGUSDT_5m_updated.csv"

def analyze_spikes():
    df = pd.read_csv(CSV_PATH, parse_dates=['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    
    # Filter for weekends
    weekend_df = df[df['day'].isin(['Saturday', 'Sunday'])].copy()
    
    # Calculate average volume (rolling 20 period)
    weekend_df['vol_sma'] = weekend_df['volume'].rolling(window=20).mean()
    
    # Define a spike: volume > 10x average
    spikes = weekend_df[weekend_df['volume'] > weekend_df['vol_sma'] * 10].copy()
    
    results = []
    for idx, row in spikes.iterrows():
        # Look at the price action for the next 12 bars (1 hour)
        start_idx = idx + 1
        end_idx = idx + 13
        
        if end_idx >= len(weekend_df): continue
        
        future_data = weekend_df.iloc[start_idx:end_idx]
        
        # Was the spike green or red?
        spike_direction = "UP" if row['close'] > row['open'] else "DOWN"
        
        # Future direction
        future_change = future_data.iloc[-1]['close'] - row['close']
        future_dir = "UP" if future_change > 0 else "DOWN"
        
        results.append({
            'time': row['open_time'],
            'spike_dir': spike_direction,
            'future_dir': future_dir,
            'change': future_change
        })
        
    res_df = pd.DataFrame(results)
    if res_df.empty:
        print("No similar spikes found.")
        return

    print(f"Found {len(res_df)} similar spikes on weekends.")
    
    # Correlation between spike and future move
    # If spike was UP, what % followed through?
    up_spikes = res_df[res_df['spike_dir'] == 'UP']
    if not up_spikes.empty:
        up_reversal = (up_spikes['future_dir'] == 'DOWN').mean() * 100
        print(f"\nAfter an UP spike: {up_reversal:.1f}% REVERSED (Closed lower 1 hour later)")
        print(f"Avg Change after 1 hour: ${up_spikes['change'].mean():.2f}")

    down_spikes = res_df[res_df['spike_dir'] == 'DOWN']
    if not down_spikes.empty:
        down_reversal = (down_spikes['future_dir'] == 'UP').mean() * 100
        print(f"\nAfter a DOWN spike: {down_reversal:.1f}% REVERSED (Closed higher 1 hour later)")
        print(f"Avg Change after 1 hour: ${down_spikes['change'].mean():.2f}")

if __name__ == "__main__":
    analyze_spikes()
