import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

def analyze_btc_weekend_strategy():
    # Load Data
    df = pd.read_csv('BTCUSDT_5m_updated.csv', parse_dates=['open_time'])
    df['day'] = df['open_time'].dt.day_name()
    df['hour'] = df['open_time'].dt.hour
    
    # Strategy Parameters
    anchor_hour = 8
    entry_offset = 500.0
    sl_offset = 2500.0
    
    # Get Saturday 8 AM Anchors
    anchors = df[(df['day'] == 'Saturday') & (df['hour'] == anchor_hour) & (df['open_time'].dt.minute == 0)].copy()
    
    trades = []
    
    for _, anchor_row in anchors.iterrows():
        anchor_time = anchor_row['open_time']
        anchor_price = anchor_row['open']
        entry_price = anchor_price - entry_offset
        sl_price = anchor_price - sl_offset
        
        # Window: Saturday 8 AM to Monday 12 PM (52 hours)
        # 52 hours covers: Sat (16h left), Sun (24h), Mon (12h) = 52 hours
        end_time = anchor_time + pd.Timedelta(hours=52)
        monday_12pm = anchor_time + pd.Timedelta(hours=52)
        
        w_data = df[(df['open_time'] > anchor_time) & (df['open_time'] <= end_time)]
        
        if w_data.empty: continue
        
        in_position = False
        actual_entry = 0
        trade_entry_time = None
        
        for idx, row in w_data.iterrows():
            if not in_position:
                if row['low'] <= entry_price:
                    in_position = True
                    trade_entry_time = row['open_time']
                    actual_entry = min(entry_price, row['open'])
            else:
                # 1. Stop Loss Check
                if row['low'] <= sl_price:
                    pnl = sl_price - actual_entry
                    trades.append({
                        'entry_time': trade_entry_time,
                        'exit_time': row['open_time'],
                        'pnl': pnl,
                        'type': 'SL',
                        'entry_price': actual_entry,
                        'exit_price': sl_price
                    })
                    in_position = False
                    break
                
                # 2. Recovery Check (Monday Effect Logic)
                # 70% at anchor, 30% at Monday 12 PM
                if row['high'] >= anchor_price:
                    # Check if we have hit Monday 12 PM already (shouldn't happen before recovery in most cases)
                    # For 70% of the position, we exit now.
                    # For 30%, we wait until the end of the window (Monday 12 PM).
                    
                    exit_price_70 = anchor_price
                    # Find price at Monday 12 PM
                    exit_price_30 = w_data.iloc[-1]['close']
                    
                    # Weighted PnL
                    pnl_70 = (exit_price_70 - actual_entry) * 0.7
                    pnl_30 = (exit_price_30 - actual_entry) * 0.3
                    total_pnl = pnl_70 + pnl_30
                    
                    trades.append({
                        'entry_time': trade_entry_time,
                        'exit_time': row['open_time'], # Exit time for the bulk
                        'pnl': total_pnl,
                        'type': 'TP_MONDAY',
                        'entry_price': actual_entry,
                        'exit_price': anchor_price
                    })
                    in_position = False
                    break
                    
        # Exit at end of window if still in position
        if in_position:
            last_price = w_data.iloc[-1]['close']
            pnl = last_price - actual_entry
            trades.append({
                'entry_time': trade_entry_time,
                'exit_time': w_data.iloc[-1]['open_time'],
                'pnl': pnl,
                'type': 'EOW',
                'entry_price': actual_entry,
                'exit_price': last_price
            })

    tdf = pd.DataFrame(trades)
    if tdf.empty:
        print("No trades triggered.")
        return

    # Statistics
    tdf['cumulative_pnl'] = tdf['pnl'].cumsum()
    tdf['drawdown'] = tdf['cumulative_pnl'] - tdf['cumulative_pnl'].cummax()
    
    win_rate = (tdf['pnl'] > 0).mean() * 100
    profit_factor = abs(tdf[tdf['pnl'] > 0]['pnl'].sum() / tdf[tdf['pnl'] < 0]['pnl'].sum()) if any(tdf['pnl'] < 0) else np.inf
    avg_trade = tdf['pnl'].mean()
    max_dd = tdf['drawdown'].min()
    
    # Visualization
    fig = make_subplots(rows=2, cols=2, 
                        subplot_titles=("Equity Curve (Cumulative PnL)", "PnL Distribution", 
                                        "Drawdown", "Outcome Distribution"),
                        specs=[[{"type": "scatter"}, {"type": "histogram"}],
                               [{"type": "scatter"}, {"type": "pie"}]])

    # 1. Equity Curve
    fig.add_trace(go.Scatter(x=tdf['entry_time'], y=tdf['cumulative_pnl'], name='Equity Curve', line=dict(color='#50C878', width=2)), row=1, col=1)
    
    # 2. PnL Distribution
    fig.add_trace(go.Histogram(x=tdf['pnl'], name='PnL Dist', marker_color='gold'), row=1, col=1, secondary_y=False) # Wait, adding to same subplot
    fig.add_trace(go.Histogram(x=tdf['pnl'], name='PnL Distribution', marker_color='gold'), row=1, col=2)

    # 3. Drawdown
    fig.add_trace(go.Scatter(x=tdf['entry_time'], y=tdf['drawdown'], name='Drawdown', fill='tozeroy', line=dict(color='crimson')), row=2, col=1)

    # 4. Outcome Pie
    counts = tdf['type'].value_counts()
    fig.add_trace(go.Pie(labels=counts.index, values=counts.values, name='Outcomes'), row=2, col=2)

    fig.update_layout(title_text=f"BTC Master Weekend Strategy (Sat 8AM Anchor) Analysis<br>Win Rate: {win_rate:.1f}% | Profit Factor: {profit_factor:.2f} | Avg Trade: ${avg_trade:.2f} | Max DD: ${max_dd:.2f}",
                    template="plotly_dark", height=800, showlegend=False)
    
    output_file = "BTC_Strategy_Performance.html"
    fig.write_html(output_file)
    
    # Save Trade Log
    tdf.to_csv("BTC_Weekend_Trade_Log.csv", index=False)
    print(f"Analysis complete. Statistics saved to {output_file} and trade log to BTC_Weekend_Trade_Log.csv")
    
    # Print Text Stats
    print(f"\n--- Strategy Statistics ---")
    print(f"Total Trades:    {len(tdf)}")
    print(f"Win Rate:        {win_rate:.1f}%")
    print(f"Profit Factor:   {profit_factor:.2f}")
    print(f"Average PnL:     ${avg_trade:.2f}")
    print(f"Total PnL:       ${tdf['pnl'].sum():.2f}")
    print(f"Max Drawdown:    ${max_dd:.2f}")

if __name__ == "__main__":
    analyze_btc_weekend_strategy()
