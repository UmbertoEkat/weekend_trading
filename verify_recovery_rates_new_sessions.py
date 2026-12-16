"""
Verification of 100% Recovery Rate using NEW Session Standards.
BTC Friday Close: Saturday 08:00 AM PHT
PAXG Friday Close: Saturday 05:00 AM PHT
"""

import pandas as pd
import numpy as np

# Constants
BTC_CSV = "BTCUSDT_5m_updated.csv"
PAXG_CSV = "PAXGUSDT_5m_updated.csv"

def verify_btc_recovery():
    print("\n--- BTC RECOVERY VERIFICATION (Ref: Saturday 08:00 AM PHT) ---")
    df = pd.read_csv(BTC_CSV, parse_dates=['open_time'])
    
    # Identify "Friday Close" points (Saturday 08:00 AM)
    # Filter for all Saturdays at 08:00
    ref_points = df[(df['open_time'].dt.day_name() == 'Saturday') & 
                    (df['open_time'].dt.hour == 8) & 
                    (df['open_time'].dt.minute == 0)].copy()
    
    results = []
    for _, ref_row in ref_points.iterrows():
        ref_time = ref_row['open_time']
        ref_price = ref_row['open'] # Price at the start of the 8am candle
        
        # Weekend Window: From this ref_time until Monday 08:00 AM
        end_time = ref_time + pd.Timedelta(days=2)
        weekend_data = df[(df['open_time'] > ref_time) & (df['open_time'] <= end_time)]
        
        if weekend_data.empty: continue
        
        low_reached = weekend_data['low'].min()
        high_reached = weekend_data['high'].max()
        
        dip_pct = (low_reached - ref_price) / ref_price * 100
        recovered = high_reached >= ref_price
        
        results.append({'dip_pct': dip_pct, 'recovered': recovered})
        
    res_df = pd.DataFrame(results)
    thresholds = [0.5, 1.0, 2.0]
    for t in thresholds:
        subset = res_df[res_df['dip_pct'] <= -t]
        if not subset.empty:
            rate = subset['recovered'].mean() * 100
            print(f"If dropped > {t:.1f}% below Sat 8AM: {rate:.1f}% recovery rate ({len(subset)} occurrences)")

def verify_paxg_recovery():
    print("\n--- PAXG RECOVERY VERIFICATION (Ref: Saturday 05:00 AM PHT) ---")
    df = pd.read_csv(PAXG_CSV, parse_dates=['open_time'])
    
    # Identify "Friday Close" points (Saturday 05:00 AM)
    ref_points = df[(df['open_time'].dt.day_name() == 'Saturday') & 
                    (df['open_time'].dt.hour == 5) & 
                    (df['open_time'].dt.minute == 0)].copy()
    
    results = []
    for _, ref_row in ref_points.iterrows():
        ref_time = ref_row['open_time']
        ref_price = ref_row['open']
        
        # Weekend Window: From Saturday 06:00 AM (after maintenance) to Monday 05:00 AM
        start_trade = ref_time + pd.Timedelta(hours=1)
        end_trade = ref_time + pd.Timedelta(days=2)
        weekend_data = df[(df['open_time'] >= start_trade) & (df['open_time'] <= end_trade)]
        
        if weekend_data.empty: continue
        
        low_reached = weekend_data['low'].min()
        high_reached = weekend_data['high'].max()
        
        dip_pct = (low_reached - ref_price) / ref_price * 100
        recovered = high_reached >= ref_price
        
        results.append({'dip_pct': dip_pct, 'recovered': recovered})
        
    res_df = pd.DataFrame(results)
    thresholds = [0.2, 0.5, 1.0]
    for t in thresholds:
        subset = res_df[res_df['dip_pct'] <= -t]
        if not subset.empty:
            rate = subset['recovered'].mean() * 100
            print(f"If dropped > {t:.1f}% below Sat 5AM: {rate:.1f}% recovery rate ({len(subset)} occurrences)")

if __name__ == "__main__":
    verify_btc_recovery()
    verify_paxg_recovery()
