"""
Analyze Frequency of Repeat Weekend Dips.
How many times can we trade the same weekend? (Saturday vs Sunday breakdown)
"""

import pandas as pd
import numpy as np

# Constants
BTC_CSV = "BTCUSDT_5m_updated.csv"
PAXG_CSV = "PAXGUSDT_5m_updated.csv"

# Entry offsets from our refined research
BTC_ENTRY_OFFSET = 500.0
PAXG_ENTRY_OFFSET = 15.0

def analyze_repeats(path, label, offset, anchor_hour):
    print(f"\n--- {label} REPEAT DIP ANALYSIS (Offset: ${offset}) ---")
    df = pd.read_csv(path, parse_dates=['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    df['hour'] = df['open_time'].dt.hour
    
    # 1. Get Anchor points
    ref_points = df[(df['day'] == 'Saturday') & (df['hour'] == anchor_hour) & (df['open_time'].dt.minute == 0)]
    
    all_weekends_count = []
    
    for _, ref_row in ref_points.iterrows():
        ref_time = ref_row['open_time']
        ref_price = ref_row['open']
        target_entry = ref_price - offset
        
        # Weekend Window: Saturday Anchor to Monday 8AM
        end_time = ref_time + pd.Timedelta(days=2)
        w_data = df[(df['open_time'] > ref_time) & (df['open_time'] <= end_time)]
        
        if w_data.empty: continue
        
        # Tracking Trades in this specific weekend
        trades_count = 0
        in_position = False
        sat_trades = 0
        sun_trades = 0
        
        for _, row in w_data.iterrows():
            if not in_position:
                if row['low'] <= target_entry:
                    in_position = True
                    trades_count += 1
                    if row['open_time'].day_name() == 'Saturday': sat_trades += 1
                    else: sun_trades += 1
            else:
                # Target TP is the Anchor Price
                if row['high'] >= ref_price:
                    in_position = False
                    
        all_weekends_count.append({
            'total': trades_count,
            'sat': sat_trades,
            'sun': sun_trades
        })
        
    res_df = pd.DataFrame(all_weekends_count)
    
    # Statistics
    multi_trades = res_df[res_df['total'] > 1]
    print(f"Total Weekends Analyzed: {len(res_df)}")
    print(f"Weekends with at least 1 trade: {len(res_df[res_df['total'] > 0])}")
    print(f"Weekends with REPEAT trades (>1): {len(multi_trades)} ({len(multi_trades)/len(res_df)*100:.1f}%)")
    
    if not res_df.empty:
        print(f"Max Trades in one weekend: {res_df['total'].max()}")
        print(f"Avg Trades per active weekend: {res_df[res_df['total'] > 0]['total'].mean():.2f}")
        
        print(f"\nBreakdown by Day (Total successful round-trips):")
        print(f"Saturdays: {res_df['sat'].sum()} trades")
        print(f"Sundays:   {res_df['sun'].sum()} trades")

if __name__ == "__main__":
    # anchor_hour for BTC is 8, for PAXG is 0
    analyze_repeats(BTC_CSV, "BTC", BTC_ENTRY_OFFSET, 8)
    analyze_repeats(PAXG_CSV, "PAXG", PAXG_ENTRY_OFFSET, 0)
