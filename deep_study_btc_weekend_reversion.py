"""
Deep Study: BTC Friday Close (Saturday 08:00 AM PHT) Mean Reversion.
Analyzes optimal entry offsets, TP targets, and recovery statistics.
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go

# Constants
CSV_PATH = "BTCUSDT_5m_updated.csv"

def run_deep_study():
    print("Loading BTC updated data...")
    df = pd.read_csv(CSV_PATH, parse_dates=['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    df['hour'] = df['open_time'].dt.hour
    df['date'] = df['open_time'].dt.date
    
    # 1. Extract Saturday 08:00 AM PHT Closes
    sat_8am_points = df[(df['day'] == 'Saturday') & (df['hour'] == 8) & (df['open_time'].dt.minute == 0)].copy()
    
    weekend_results = []
    
    for _, ref_row in sat_8am_points.iterrows():
        ref_time = ref_row['open_time']
        ref_price = ref_row['open']
        
        # Weekend Window: Saturday 08:00 AM to Monday 08:00 AM
        end_time = ref_time + pd.Timedelta(days=2)
        w_data = df[(df['open_time'] > ref_time) & (df['open_time'] <= end_time)].copy()
        
        if w_data.empty: continue
        
        # Find max dip relative to Sat 8AM
        max_dip = w_data['low'].min() - ref_price
        
        # Recovery timing (hitting ref_price again)
        recovery_events = w_data[w_data['high'] >= ref_price]
        recovered = not recovery_events.empty
        recovery_time = (recovery_events.iloc[0]['open_time'] - ref_time).total_seconds() / 3600 if recovered else None
        recovery_hour = recovery_events.iloc[0]['hour'] if recovered else None
        
        weekend_results.append({
            'date': ref_time.date(),
            'ref_price': ref_price,
            'max_dip': max_dip,
            'recovered': recovered,
            'recovery_delay_hrs': recovery_time,
            'recovery_hour_pht': recovery_hour
        })
        
    res_df = pd.DataFrame(weekend_results)
    
    print("\n--- 1. OPTIMAL ENTRY STUDY (USDT OFFSET) ---")
    # For BTC, offsets need to be larger ($200 to $2000)
    offsets = [200, 400, 600, 800, 1000, 1500, 2000]
    for o in offsets:
        triggered = res_df[res_df['max_dip'] <= -o]
        if not triggered.empty:
            rate = triggered['recovered'].mean() * 100
            print(f"Entry at -$ {o:4d}: {rate:5.1f}% Recovery | {len(triggered)} trades triggered")

    print("\n--- 2. RECOVERY TIMING ---")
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
    valid_dips = res_df['max_dip'].dropna()
    if not valid_dips.empty:
        worst_dip = valid_dips.min()
        print(f"Max Historical Drawdown: ${abs(worst_dip):.2f}")
        # Suggested stop loss based on 95th percentile of dips to filter rare extremes
        p95_dip = res_df['max_dip'].quantile(0.05)
        print(f"95% of Dips are above:  ${abs(p95_dip):.2f}")
        print(f"Recommended Stop Loss: > ${abs(p95_dip * 1.2):.2f}")

    # 4. Charting Dips
    fig = go.Figure()
    fig.add_trace(go.Histogram(x=res_df['max_dip'], nbinsx=50, marker_color='orange'))
    fig.update_layout(title="Distribution of BTC Weekend Dips from Saturday 8AM (USDT)", template="plotly_dark")
    fig.write_html("BTC_weekend_dip_distribution.html")
    
    return res_df

if __name__ == "__main__":
    run_deep_study()
