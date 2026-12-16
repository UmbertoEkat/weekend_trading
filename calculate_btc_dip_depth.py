import pandas as pd
import numpy as np

def calculate_average_dip():
    # Load BTC Data
    df = pd.read_csv('BTCUSDT_5m_updated.csv', parse_dates=['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    df['hour'] = df['open_time'].dt.hour
    
    # Saturday 8 AM Anchor (Institutional Reset / Friday Magnet)
    anchor_hour = 8
    anchors = df[(df['day'] == 'Saturday') & (df['hour'] == anchor_hour) & (df['open_time'].dt.minute == 0)]
    
    dip_records = []
    
    for _, anchor_row in anchors.iterrows():
        anchor_time = anchor_row['open_time']
        anchor_price = anchor_row['open']
        
        # Look ahead until Monday 12 PM
        end_time = anchor_time + pd.Timedelta(hours=52)
        w_data = df[(df['open_time'] > anchor_time) & (df['open_time'] <= end_time)]
        
        if w_data.empty: continue
        
        # We want to find the lowest price reached BEFORE returning to anchor_price
        # If it never dips below anchor_price, the dip is 0.
        
        has_dipped = False
        max_dip_for_this_weekend = 0
        
        for _, row in w_data.iterrows():
            # If price is below anchor, we are in a "dip"
            if row['low'] < anchor_price:
                has_dipped = True
                current_dip = anchor_price - row['low']
                if current_dip > max_dip_for_this_weekend:
                    max_dip_for_this_weekend = current_dip
            
            # If price hits or exceeds anchor AFTER starting a dip, the dip "ends"
            if has_dipped and row['high'] >= anchor_price:
                break
                
        # Record only if there was actually a dip (to answer "average dip" correctly)
        # Or record 0 if no dip occurred. Usually, users want average of actual dips.
        dip_records.append({
            'time': anchor_time,
            'anchor_price': anchor_price,
            'max_dip': max_dip_for_this_weekend,
            'pct_dip': (max_dip_for_this_weekend / anchor_price) * 100 if anchor_price > 0 else 0
        })
        
    dip_df = pd.DataFrame(dip_records)
    
    # Filter for weekends where a dip actually occurred (> 0)
    actual_dips = dip_df[dip_df['max_dip'] > 0]
    
    print(f"\n--- BTC Weekend Dip Analysis (Relative to Sat 8AM Anchor) ---")
    print(f"Total Weekends Analyzed: {len(dip_df)}")
    print(f"Weekends with Dips:      {len(actual_dips)} ({len(actual_dips)/len(dip_df)*100:.1f}%)")
    print(f"\nAverage Dip (USD):       ${actual_dips['max_dip'].mean():.2f}")
    print(f"Median Dip (USD):        ${actual_dips['max_dip'].median():.2f}")
    print(f"Max Dip (USD):           ${actual_dips['max_dip'].max():.2f}")
    print(f"Min Dip (USD):           ${actual_dips['max_dip'].min():.2f}")
    
    print(f"\nAverage Dip (%):         {actual_dips['pct_dip'].mean():.2f}%")
    print(f"Median Dip (%):          {actual_dips['pct_dip'].median():.2f}%")
    print(f"Max Dip (%):             {actual_dips['pct_dip'].max():.2f}%")

    # Quantiles for better risk management
    print(f"\nDip Depth Probabilities (Percentiles):")
    for q in [0.25, 0.5, 0.75, 0.9, 0.95]:
        val = actual_dips['max_dip'].quantile(q)
        print(f"{int(q*100)}th Percentile: ${val:.2f}")

if __name__ == "__main__":
    calculate_average_dip()
