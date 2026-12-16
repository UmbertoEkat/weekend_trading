"""
Analyze Rips vs Dips during the Golden Hours.
Does the price revert to the anchor after an upward spike?
"""

import pandas as pd
import numpy as np

# Constants
BTC_CSV = "BTCUSDT_5m_updated.csv"
PAXG_CSV = "PAXGUSDT_5m_updated.csv"

def analyze_directional_reversion(path, label, anchor_hour, threshold_usd):
    print(f"\n--- {label} RIPS vs DIPS (Golden Hour: {anchor_hour:02d}:00 PHT) ---")
    df = pd.read_csv(path, parse_dates=['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    df['hour'] = df['open_time'].dt.hour
    
    # 1. Get Anchor points (Saturday)
    ref_points = df[(df['day'] == 'Saturday') & (df['hour'] == anchor_hour) & (df['open_time'].dt.minute == 0)]
    
    results = []
    for _, ref_row in ref_points.iterrows():
        ref_time = ref_row['open_time']
        ref_price = ref_row['open']
        
        # Look at the window (Next 4 hours after anchor)
        window_end = ref_time + pd.Timedelta(hours=4)
        w_data = df[(df['open_time'] > ref_time) & (df['open_time'] <= window_end)]
        
        if w_data.empty: continue
        
        max_high = w_data['high'].max()
        max_low = w_data['low'].min()
        
        rip_depth = max_high - ref_price
        dip_depth = ref_price - max_low
        
        # Did it recover? (We look at the REST of the weekend)
        weekend_end = ref_time + pd.Timedelta(days=2)
        full_weekend = df[(df['open_time'] > ref_time) & (df['open_time'] <= weekend_end)]
        
        rip_recovered = not full_weekend[full_weekend['low'] <= ref_price].empty
        dip_recovered = not full_weekend[full_weekend['high'] >= ref_price].empty
        
        results.append({
            'rip': rip_depth,
            'dip': dip_depth,
            'rip_rec': rip_recovered,
            'dip_rec': dip_recovered
        })
        
    res_df = pd.DataFrame(results)
    
    # Threshold Analysis
    # RIP Recovery
    rips = res_df[res_df['rip'] >= threshold_usd]
    if not rips.empty:
        rate = rips['rip_rec'].mean() * 100
        print(f"UPWARD SPIKES (Rips > ${threshold_usd}): {rate:.1f}% Recovery rate to Anchor ({len(rips)} events)")
    
    # DIP Recovery
    dips = res_df[res_df['dip'] >= threshold_usd]
    if not dips.empty:
        rate = dips['dip_rec'].mean() * 100
        print(f"DOWNWARD SPIKES (Dips > ${threshold_usd}): {rate:.1f}% Recovery rate to Anchor ({len(dips)} events)")

if __name__ == "__main__":
    # Thresholds: $500 for BTC, $15 for PAXG
    analyze_directional_reversion(BTC_CSV, "BTC", 8, 500.0)
    analyze_directional_reversion(PAXG_CSV, "PAXG", 0, 15.0)
