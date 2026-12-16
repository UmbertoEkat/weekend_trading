"""
Analyze late-stage recovery probabilities on Mondays.
Focuses on "failed" weekend setups that recover during Monday's sessions.
"""

import pandas as pd
import numpy as np

CSV_PATH = "PAXGUSDT_5m_updated.csv"

def analyze_monday_recovery():
    df = pd.read_csv(CSV_PATH, parse_dates=['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    df['hour'] = df['open_time'].dt.hour
    
    # Identify Weekend Anchors (Sat 00:00)
    anchors = df[(df['day'] == 'Saturday') & (df['hour'] == 0) & (df['open_time'].dt.minute == 0)]
    
    results = []
    
    for _, anchor_row in anchors.iterrows():
        anchor_time = anchor_row['open_time']
        anchor_price = anchor_row['open']
        
        # Check status at Monday 08:00 AM (Monday Morning)
        monday_start = anchor_time + pd.Timedelta(hours=56) # Sat 00 + 56h = Mon 08:00
        monday_end = anchor_time + pd.Timedelta(hours=72)   # Mon 23:55
        
        weekend_data = df[(df['open_time'] > anchor_time) & (df['open_time'] < monday_start)]
        monday_data = df[(df['open_time'] >= monday_start) & (df['open_time'] < monday_end)]
        
        if weekend_data.empty or monday_data.empty: continue
        
        # Did it recover DURING the weekend?
        weekend_rec = not weekend_data[weekend_data['high'] >= anchor_price].empty
        
        if not weekend_rec:
            # This is a "Failed Weekend" - let's see what happened on Monday
            monday_rec = not monday_data[monday_data['high'] >= anchor_price].empty
            
            rec_time = None
            if monday_rec:
                rec_row = monday_data[monday_data['high'] >= anchor_price].iloc[0]
                rec_time = rec_row['open_time']
            
            results.append({
                'anchor_time': anchor_time,
                'recovered_on_monday': monday_rec,
                'recovery_time': rec_time
            })
            
    res_df = pd.DataFrame(results)
    if res_df.empty:
        print("No cases found where a weekend failed to recover.")
        return

    print(f"Cases of Weekend 'Failure' (below anchor at Mon 08:00): {len(res_df)}")
    
    monday_win_rate = res_df['recovered_on_monday'].mean() * 100
    print(f"Monday Late Recovery Probability: {monday_win_rate:.1f}%")
    
    if monday_win_rate > 0:
        recovered = res_df[res_df['recovered_on_monday'] == True].copy()
        recovered['hour'] = recovered['recovery_time'].dt.hour
        print("\nCommon Hours of Monday Recovery (PHT):")
        print(recovered['hour'].value_counts().head(3))

if __name__ == "__main__":
    analyze_monday_recovery()
