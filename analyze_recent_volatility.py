import pandas as pd

def analyze_recent_volatility():
    df = pd.read_csv('BTCUSDT_5m_updated.csv', parse_dates=['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    df['hour'] = df['open_time'].dt.hour
    
    anchor_hour = 8
    anchors = df[(df['day'] == 'Saturday') & (df['hour'] == anchor_hour) & (df['open_time'].dt.minute == 0)]
    
    # Get last 10 weekends
    recent_anchors = anchors.tail(10)
    
    recent_stats = []
    for _, anchor_row in recent_anchors.iterrows():
        anchor_time = anchor_row['open_time']
        anchor_price = anchor_row['open']
        end_time = anchor_time + pd.Timedelta(hours=52)
        
        w_data = df[(df['open_time'] > anchor_time) & (df['open_time'] <= end_time)]
        if w_data.empty: continue
        
        max_price = w_data['high'].max()
        min_price = w_data['low'].min()
        
        max_dip = anchor_price - min_price
        max_rip = max_price - anchor_price
        
        recent_stats.append({
            'date': anchor_time.strftime('%Y-%m-%d'),
            'anchor': anchor_price,
            'max_dip': max_dip if max_dip > 0 else 0,
            'max_rip': max_rip if max_rip > 0 else 0
        })
        
    res_df = pd.DataFrame(recent_stats)
    print("\n--- RECENT VOLATILITY (Last 10 Weekends) ---")
    print(res_df.to_string(index=False))
    print(f"\nRecent Avg Dip: ${res_df['max_dip'].mean():.2f}")
    print(f"Recent Avg Rip: ${res_df['max_rip'].mean():.2f}")
    print(f"Recent Max Dip: ${res_df['max_dip'].max():.2f}")

if __name__ == "__main__":
    analyze_recent_volatility()
