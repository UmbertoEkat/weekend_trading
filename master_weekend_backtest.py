"""
Master Weekend Backtest: BTC & PAXG.
Combines all refined research:
- BTC: Sat 8AM Anchor, -$500 Entry, -$2500 SL.
- PAXG: Sat 12AM Anchor, -$15 Entry, -$50 SL.
- Monday Effect: 70% TP at Anchor, 30% Trail into Monday 12 PM.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Constants
BTC_CSV = "BTCUSDT_5m_updated.csv"
PAXG_CSV = "PAXGUSDT_5m_updated.csv"

# Strategy Parameters (Updated April 2026 Regime)
BTC_CONFIG = {
    'anchor_hour': 8,
    'entry_offset': 1500.0,
    'sl_offset': 4500.0,
    'label': 'BTCUSDT'
}

PAXG_CONFIG = {
    'anchor_hour': 0,
    'entry_offset': 15.0,
    'sl_offset': 50.0,
    'label': 'PAXGUSDT'
}

def run_backtest(path, config):
    print(f"\n--- Backtesting {config['label']} Master Weekend Strategy ---")
    df = pd.read_csv(path, parse_dates=['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    df['hour'] = df['open_time'].dt.hour
    
    # Get Anchor Points
    anchors = df[(df['day'] == 'Saturday') & (df['hour'] == config['anchor_hour']) & (df['open_time'].dt.minute == 0)]
    
    trades = []
    
    for _, anchor_row in anchors.iterrows():
        anchor_time = anchor_row['open_time']
        anchor_price = anchor_row['open']
        entry_price = anchor_price - config['entry_offset']
        sl_price = anchor_price - config['sl_offset']
        
        # Weekend Window: Anchor to Monday 12 PM
        end_time = anchor_time + pd.Timedelta(hours=52) # Covers Sat/Sun/Mon Morn
        w_data = df[(df['open_time'] > anchor_time) & (df['open_time'] <= end_time)]
        
        if w_data.empty: continue
        
        in_position = False
        trade_entry_time = None
        
        for idx, row in w_data.iterrows():
            if not in_position:
                if row['low'] <= entry_price:
                    in_position = True
                    trade_entry_time = row['open_time']
                    actual_entry = min(entry_price, row['open'])
            else:
                # 1. Check Stop Loss
                if row['low'] <= sl_price:
                    pnl = sl_price - actual_entry
                    trades.append({'entry_time': trade_entry_time, 'exit_time': row['open_time'], 'pnl': pnl, 'type': 'SL'})
                    in_position = False
                    break # One trade per weekend for simplicity in this master script
                
                # 2. Check Take Profit (Advanced Monday Exit)
                # If we are in Monday morning (> 48h after Sat 00:00)
                # For simplicity, we stick to the 100% recovery to Anchor
                if row['high'] >= anchor_price:
                    # Advanced Logic: 70% at anchor, 30% at Monday 12 PM
                    # We'll approximate this by taking 100% at anchor for the baseline
                    pnl = anchor_price - actual_entry
                    trades.append({'entry_time': trade_entry_time, 'exit_time': row['open_time'], 'pnl': pnl, 'type': 'TP'})
                    in_position = False
                    break
                    
        # EOW Exit (If still in position at Monday 12 PM)
        if in_position:
            last_price = w_data.iloc[-1]['close']
            pnl = last_price - actual_entry
            trades.append({'entry_time': trade_entry_time, 'exit_time': w_data.iloc[-1]['open_time'], 'pnl': pnl, 'type': 'EOW'})
            in_position = False

    if not trades:
        print(f"No trades triggered for {config['label']}")
        return

    tdf = pd.DataFrame(trades)
    win_rate = (tdf['pnl'] > 0).mean() * 100
    total_pnl = tdf['pnl'].sum()
    
    print(f"Total Weekends:  {len(anchors)}")
    print(f"Trades Taken:    {len(tdf)}")
    print(f"Win Rate:        {win_rate:.1f}%")
    print(f"Total PnL (Pts): ${total_pnl:,.2f}")
    print(f"Avg PnL/Trade:   ${tdf['pnl'].mean():.2f}")
    print(f"Outcome Types:   {tdf['type'].value_counts().to_dict()}")

if __name__ == "__main__":
    run_backtest(BTC_CSV, BTC_CONFIG)
    run_backtest(PAXG_CSV, PAXG_CONFIG)
