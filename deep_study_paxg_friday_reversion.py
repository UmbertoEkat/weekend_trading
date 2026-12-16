"""
Deep Study: PAXG Friday Close (Midnight PHT) Mean Reversion.
Analyzes optimal entry offsets, TP targets, and hourly probabilities.
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Constants
CSV_PATH = "PAXGUSDT_5m_updated.csv"

def run_deep_study():
    print("Loading PAXG updated data...")
    df = pd.read_csv(CSV_PATH, parse_dates=['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    df['hour'] = df['open_time'].dt.hour
    df['date'] = df['open_time'].dt.date
    
    # 1. Extract Friday Midnight Closes (Saturday 00:00)
    midnight_closes = df[(df['day'] == 'Saturday') & (df['hour'] == 0) & (df['open_time'].dt.minute == 0)].copy()
    
    weekend_results = []
    
    for _, ref_row in midnight_closes.iterrows():
        ref_time = ref_row['open_time']
        ref_price = ref_row['open']
        
        # Weekend Window: Saturday 00:00 to Monday 05:00 AM (Institutional Re-open)
        end_time = ref_time + pd.Timedelta(hours=53) # 48h (Sat/Sun) + 5h (Mon early)
        w_data = df[(df['open_time'] > ref_time) & (df['open_time'] <= end_time)].copy()
        
        if w_data.empty: continue
        
        # Find max dip and recovery timing
        max_dip = w_data['low'].min() - ref_price
        
        # When does it first hit the Friday close again?
        recovery_events = w_data[w_data['high'] >= ref_price]
        recovered = not recovery_events.empty
        recovery_time = (recovery_events.iloc[0]['open_time'] - ref_time).total_seconds() / 3600 if recovered else None
        recovery_hour = recovery_events.iloc[0]['hour'] if recovered else None
        
        weekend_results.append({
            'date': ref_time.date(),
            'fri_close': ref_price,
            'max_dip': max_dip,
            'recovered': recovered,
            'recovery_delay_hrs': recovery_time,
            'recovery_hour_pht': recovery_hour
        })
        
    res_df = pd.DataFrame(weekend_results)
    
    print("\n--- 1. OPTIMAL ENTRY STUDY (USDT OFFSET) ---")
    offsets = [5, 10, 15, 20, 30, 40, 50]
    for o in offsets:
        triggered = res_df[res_df['max_dip'] <= -o]
        if not triggered.empty:
            rate = triggered['recovered'].mean() * 100
            print(f"Entry at -$ {o:2d}: {rate:5.1f}% Recovery | {len(triggered)} trades triggered")

    print("\n--- 2. RECOVERY TIMING (When does it snap back?) ---")
    if not res_df[res_df['recovered']].empty:
        avg_wait = res_df['recovery_delay_hrs'].mean()
        median_wait = res_df['recovery_delay_hrs'].median()
        print(f"Avg Time to Recover:    {avg_wait:.1f} hours")
        print(f"Median Time to Recover: {median_wait:.1f} hours")
        
        # Hourly Distribution
        hourly_counts = res_df['recovery_hour_pht'].value_counts().sort_index()
        top_hour = int(hourly_counts.idxmax())
        print(f"Most Probable Recovery Hour: {top_hour:02d}:00 PHT")

    print("\n--- 3. STOP LOSS ANALYSIS ---")
    # What is the "Worst Case" dip before recovery?
    valid_dips = res_df['max_dip'].dropna()
    if not valid_dips.empty:
        worst_dip = valid_dips.min()
        print(f"Max Historical Drawdown during weekend: ${abs(worst_dip):.2f}")
        print(f"Recommended Stop Loss: > ${abs(worst_dip * 1.1):.2f} (to avoid outliers)")

    # 4. Visualization of Dip Depths
    fig = go.Figure()
    fig.add_trace(go.Histogram(x=res_df['max_dip'], nbinsx=50, name="Max Weekend Dips", marker_color='red'))
    fig.update_layout(title="Distribution of PAXG Weekend Dips from Friday Close (USDT)", 
                      xaxis_title="Dip Depth (USDT)", template="plotly_dark")
    fig.write_html("PAXG_weekend_dip_distribution.html")
    
    return res_df

if __name__ == "__main__":
    run_deep_study()
