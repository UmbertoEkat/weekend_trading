import pandas as pd
import plotly.graph_objects as go
import os

def calculate_btc_weekend_ranges():
    # Load the data
    file_path = 'project_folders/weekend_trading/BTCUSDT_5m_updated.csv'
    df = pd.read_csv(file_path)
    
    # Convert open_time to datetime
    df['open_time'] = pd.to_datetime(df['open_time'])
    
    # Adjust time by subtracting 8 hours to align with 08:00 session start
    # This makes 08:00 PHT today look like 00:00 PHT for the sake of 'day of week' calculation
    df['session_time'] = df['open_time'] - pd.Timedelta(hours=8)
    df['session_day'] = df['session_time'].dt.dayofweek
    
    # Filter for session weekends (Saturday and Sunday session days)
    # Saturday session: Sat 08:00 to Sun 07:55
    # Sunday session: Sun 08:00 to Mon 07:55
    weekend_df = df[df['session_day'].isin([5, 6])].copy()
    
    # Create a unique ID for each weekend using the session Saturday date
    def get_weekend_id(ts):
        if ts.dayofweek == 5: # Saturday Session
            return ts.date()
        else: # Sunday Session
            return (ts - pd.Timedelta(days=1)).date()
            
    weekend_df['weekend_date'] = weekend_df['session_time'].apply(get_weekend_id)
    
    # Calculate High - Low for each weekend
    ranges = weekend_df.groupby('weekend_date').agg({
        'high': 'max',
        'low': 'min',
        'open_time': ['min', 'max']
    }).reset_index()
    
    # Flatten columns
    ranges.columns = ['weekend_date', 'high', 'low', 'start_time', 'end_time']
    ranges['range_usd'] = ranges['high'] - ranges['low']
    
    # Save to CSV
    output_path = 'project_folders/weekend_trading/btc_weekend_ranges.csv'
    ranges.to_csv(output_path, index=False)
    print(f"Weekend ranges saved to {output_path}")
    
    # Create a Plotly chart
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=ranges['weekend_date'],
        y=ranges['range_usd'],
        name='BTC Weekend Range (USD)',
        marker_color='orange'
    ))
    
    fig.update_layout(
        title='BTC Weekend Price Ranges (High - Low in USD)',
        xaxis_title='Weekend (Saturday Date)',
        yaxis_title='Range (USD)',
        template='plotly_dark'
    )
    
    chart_path = 'project_folders/weekend_trading/btc_weekend_ranges.html'
    fig.write_html(chart_path)
    print(f"Chart saved to {chart_path}")

if __name__ == "__main__":
    calculate_btc_weekend_ranges()
