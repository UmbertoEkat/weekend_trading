import pandas as pd

def get_current_weekend_stats():
    file_path = 'project_folders/weekend_trading/BTCUSDT_5m_updated.csv'
    df = pd.read_csv(file_path)
    df['open_time'] = pd.to_datetime(df['open_time'])
    
    # Current weekend started Sat May 9, 2026 at 08:00 PHT
    start_time = pd.to_datetime('2026-05-09 08:00:00+08:00')
    
    current_weekend = df[df['open_time'] >= start_time]
    
    if current_weekend.empty:
        print("No data found for the current weekend session.")
        return

    high = current_weekend['high'].max()
    low = current_weekend['low'].min()
    current_price = current_weekend.iloc[-1]['close']
    last_ts = current_weekend.iloc[-1]['open_time']
    range_usd = high - low
    
    print(f"Current Weekend Stats (Since {start_time}):")
    print(f"Latest Timestamp: {last_ts}")
    print(f"High: ${high:,.2f}")
    print(f"Low: ${low:,.2f}")
    print(f"Current Price: ${current_price:,.2f}")
    print(f"Range: ${range_usd:,.2f}")

if __name__ == "__main__":
    get_current_weekend_stats()
