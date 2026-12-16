"""
Analyze Volatility/Volume Filter vs. Recovery Speed.
Does high volume at entry lead to a faster snap-back?
"""

import pandas as pd
import numpy as np

# Constants
BTC_CSV = "BTCUSDT_5m_updated.csv"
PAXG_CSV = "PAXGUSDT_5m_updated.csv"

# Refined Offsets
BTC_OFFSET = 500.0
PAXG_OFFSET = 15.0

def analyze_speed(path, label, offset, anchor_hour):
    print(f"\n--- {label} VOLUME vs. RECOVERY SPEED ANALYSIS ---")
    df = pd.read_csv(path, parse_dates=['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    df['hour'] = df['open_time'].dt.hour
    
    # Calculate Volume SMA (20 periods)
    df['vol_sma'] = df['volume'].rolling(window=20).mean()
    
    # Get Anchor points
    ref_points = df[(df['day'] == 'Saturday') & (df['hour'] == anchor_hour) & (df['open_time'].dt.minute == 0)]
    
    results = []
    
    for _, ref_row in ref_points.iterrows():
        ref_time = ref_row['open_time']
        ref_price = ref_row['open']
        target_entry = ref_price - offset
        
        # Weekend Window
        end_time = ref_time + pd.Timedelta(days=2)
        w_data = df[(df['open_time'] > ref_time) & (df['open_time'] <= end_time)].copy()
        
        if w_data.empty: continue
        
        in_position = False
        entry_time = None
        vol_mult = 0
        
        for idx, row in w_data.iterrows():
            if not in_position:
                if row['low'] <= target_entry:
                    in_position = True
                    entry_time = row['open_time']
                    # Calculate volume multiplier at trigger
                    vol_mult = row['volume'] / row['vol_sma'] if row['vol_sma'] > 0 else 1
            else:
                # Target TP is Anchor Price
                if row['high'] >= ref_price:
                    rec_time = (row['open_time'] - entry_time).total_seconds() / 60
                    results.append({
                        'vol_mult': vol_mult,
                        'rec_min': rec_time
                    })
                    in_position = False
                    break # One per weekend for speed study
                    
    res_df = pd.DataFrame(results)
    if res_df.empty:
        print("No trades found for analysis.")
        return

    # Split into Normal vs High Volume (> 2x Avg)
    normal_vol = res_df[res_df['vol_mult'] <= 2.0]
    high_vol = res_df[res_df['vol_mult'] > 2.0]
    
    print(f"Total Trades: {len(res_df)}")
    print(f"Normal Volume Median Recovery: {normal_vol['rec_min'].median():.1f} mins ({len(normal_vol)} trades)")
    if not high_vol.empty:
        print(f"High Volume (>2x) Median Recovery: {high_vol['rec_min'].median():.1f} mins ({len(high_vol)} trades)")
        
        speed_boost = ((normal_vol['rec_min'].median() - high_vol['rec_min'].median()) / normal_vol['rec_min'].median()) * 100
        print(f"Speed Improvement with High Volume: {speed_boost:.1f}%")
    else:
        print("Not enough high-volume events found.")

if __name__ == "__main__":
    analyze_speed(BTC_CSV, "BTC", BTC_OFFSET, 8)
    analyze_speed(PAXG_CSV, "PAXG", PAXG_OFFSET, 0)
