import pandas as pd
import numpy as np

def analyze_sunday_probability():
    df = pd.read_csv('BTCUSDT_5m_updated.csv', parse_dates=['open_time'])
    
    # 1. Identify current state
    last_row = df.iloc[-1]
    current_time = last_row['open_time']
    current_price = last_row['close']
    
    # Find the most recent Saturday 8 AM anchor
    df['day'] = df['open_time'].dt.day_name()
    df['hour'] = df['open_time'].dt.hour
    df['minute'] = df['open_time'].dt.minute
    
    anchors = df[(df['day'] == 'Saturday') & (df['hour'] == 8) & (df['minute'] == 0)]
    if anchors.empty:
        print("No anchor found.")
        return
        
    current_anchor = anchors[anchors['open_time'] <= current_time].iloc[-1]
    anchor_price = current_anchor['open']
    
    print(f"--- Current Market State (PHT) ---")
    print(f"Current Time:   {current_time}")
    print(f"Current Price:  ${current_price:,.2f}")
    print(f"Sat 8AM Anchor: ${anchor_price:,.2f}")
    print(f"Distance:       ${current_price - anchor_price:,.2f} ({(current_price/anchor_price - 1)*100:.2f}%)")
    
    # 2. Historical Analysis for Sundays at this time
    # We want to know: from Sunday ~10:30 AM until Monday 12:00 PM, 
    # what percentage of the time does the price go lower than its current level?
    
    sunday_stats = []
    
    # Iterate through historical Sundays
    for anchor_time in anchors['open_time']:
        # Target: Sunday of that weekend at the same time as now
        # Current time is Sunday 10:30 AM (approx 26.5 hours after Sat 8 AM)
        # Note: If today is Sunday, we can calculate the offset.
        offset = current_time - current_anchor['open_time']
        target_sunday_time = anchor_time + offset
        
        # Look for the price at that specific historical Sunday time
        sunday_start = df[df['open_time'] == target_sunday_time]
        if sunday_start.empty: continue
        
        start_price = sunday_start.iloc[0]['close']
        
        # Look ahead until Monday 12 PM (52 hours after Sat 8 AM)
        monday_end_time = anchor_time + pd.Timedelta(hours=52)
        window_data = df[(df['open_time'] > target_sunday_time) & (df['open_time'] <= monday_end_time)]
        
        if window_data.empty: continue
        
        lowest_in_window = window_data['low'].min()
        final_price = window_data.iloc[-1]['close']
        
        went_lower = lowest_in_window < start_price
        ended_lower = final_price < start_price
        
        sunday_stats.append({
            'time': target_sunday_time,
            'start_price': start_price,
            'lowest': lowest_in_window,
            'final': final_price,
            'went_lower': went_lower,
            'ended_lower': ended_lower,
            'max_drawdown_pct': (lowest_in_window / start_price - 1) * 100
        })
        
    sdf = pd.DataFrame(sunday_stats)
    
    if sdf.empty:
        print("Not enough historical data for this specific time offset.")
        return
        
    prob_lower = sdf['went_lower'].mean() * 100
    prob_close_lower = sdf['ended_lower'].mean() * 100
    avg_dd = sdf['max_drawdown_pct'].mean()
    
    print(f"\n--- Statistical Probabilities (Based on {len(sdf)} Historical Weekends) ---")
    print(f"Probability of going LOWER than current price before Monday 12PM: {prob_lower:.1f}%")
    print(f"Probability of closing LOWER on Monday 12PM:                     {prob_close_lower:.1f}%")
    print(f"Average max drawdown from this time:                             {avg_dd:.2f}%")
    
    # Regime Filter (April 2026 onwards)
    regime_sdf = sdf[sdf['time'] >= '2026-04-01']
    if not regime_sdf.empty:
        print(f"\n--- April 2026 Regime Stats ({len(regime_sdf)} weekends) ---")
        print(f"Regime Prob of going LOWER: {regime_sdf['went_lower'].mean() * 100:.1f}%")
        print(f"Regime Avg Max Drawdown:    {regime_sdf['max_drawdown_pct'].mean():.2f}%")

if __name__ == "__main__":
    analyze_sunday_probability()
