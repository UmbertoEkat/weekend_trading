"""
Comparative Study of Weekend Recoveries: BTC vs PAXG.
Determines recovery rate to Friday Close for both assets.
"""

import pandas as pd
import numpy as np

# Constants
BTC_CSV = "../trading_patterns_BTC/BTCUSDT_5m_futures.csv"
PAXG_CSV = "../../PAXGUSDT_5m_futures.csv"

def get_recovery_stats(path, label, thresholds):
    print(f"\n--- {label} Weekend Recovery Stats ---")
    df = pd.read_csv(path)
    df['open_time'] = pd.to_datetime(df['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    df['date'] = df['open_time'].dt.date
    
    # 1. Get Friday Closes
    fridays = df[df['day'] == 'Friday']
    friday_closes = fridays.groupby('date').tail(1)[['date', 'close']]
    friday_closes['weekend_sat'] = (pd.to_datetime(friday_closes['date']) + pd.Timedelta(days=1)).dt.date
    fri_close_map = friday_closes.set_index('weekend_sat')['close'].to_dict()
    
    # 2. Group by Weekend
    weekend_df = df[df['day'].isin(['Saturday', 'Sunday'])].copy()
    
    # Track weekends
    results = []
    for sat_date, fri_close in fri_close_map.items():
        sun_date = sat_date + pd.Timedelta(days=1)
        w_data = weekend_df[weekend_df['date'].isin([sat_date, sun_date])]
        if w_data.empty: continue
        
        low_reached = w_data['low'].min()
        high_reached = w_data['high'].max()
        
        results.append({
            'date': sat_date,
            'fri_close': fri_close,
            'low': low_reached,
            'high': high_reached,
            'max_dip': low_reached - fri_close,
            'max_dip_pct': (low_reached - fri_close) / fri_close * 100
        })
        
    res_df = pd.DataFrame(results)
    
    for t in thresholds:
        # threshold is a percentage for comparison
        dropped = res_df[res_df['max_dip_pct'] <= -t]
        if len(dropped) > 0:
            recovered = (dropped['high'] >= dropped['fri_close']).mean() * 100
            print(f"If dropped > {t:.1f}%: {recovered:.1f}% recovery rate ({len(dropped)} occurrences)")
        else:
            print(f"If dropped > {t:.1f}%: N/A (0 occurrences)")

if __name__ == "__main__":
    thresholds = [0.2, 0.5, 1.0, 1.5, 2.0]
    get_recovery_stats(BTC_CSV, "BTC", thresholds)
    get_recovery_stats(PAXG_CSV, "PAXG", thresholds)
