import pandas as pd
import plotly.graph_objects as go
from datetime import timedelta

def visualize_current_weekend():
    df = pd.read_csv('BTCUSDT_5m_updated.csv', parse_dates=['open_time'])
    
    # Get last 48 hours for context
    last_time = df.iloc[-1]['open_time']
    start_viz = last_time - timedelta(hours=48)
    v_df = df[df['open_time'] >= start_viz]
    
    # Find the Sat 8 AM anchor
    anchors = df[(df['open_time'].dt.day_name() == 'Saturday') & (df['open_time'].dt.hour == 8) & (df['open_time'].dt.minute == 0)]
    current_anchor = anchors[anchors['open_time'] <= last_time].iloc[-1]
    anchor_price = current_anchor['open']
    
    # Current Regime Stats
    avg_dip_regime = 1942.69
    target_dip_price = anchor_price - avg_dip_regime
    
    fig = go.Figure()
    
    # Candlestick
    fig.add_trace(go.Candlestick(
        x=v_df['open_time'],
        open=v_df['open'],
        high=v_df['high'],
        low=v_df['low'],
        close=v_df['close'],
        name='BTCUSDT'
    ))
    
    # Anchor Line
    fig.add_hline(y=anchor_price, line_dash="dash", line_color="cyan", 
                  annotation_text=f"Sat 8AM Anchor: ${anchor_price:,.0f}", 
                  annotation_position="top left")
    
    # April Regime Avg Dip Target
    fig.add_hline(y=target_dip_price, line_dash="dot", line_color="orange",
                  annotation_text=f"April Regime Avg Dip: ${target_dip_price:,.0f}",
                  annotation_position="bottom left")
    
    # Current Price Marker
    fig.add_trace(go.Scatter(
        x=[last_time],
        y=[df.iloc[-1]['close']],
        mode='markers+text',
        name='Current Price',
        text=[f"Current: ${df.iloc[-1]['close']:,.0f}"],
        textposition="top right",
        marker=dict(color='white', size=10)
    ))
    
    fig.update_layout(
        title=f"BTC Weekend Performance vs April Regime Benchmarks (PHT)<br>Current Dip: ${anchor_price - df.iloc[-1]['close']:,.0f} | Regime Avg Dip: ${avg_dip_regime:,.0f}",
        template="plotly_dark",
        xaxis_title="Time (PHT)",
        yaxis_title="Price (USD)",
        height=600,
        showlegend=False
    )
    
    fig.write_html("BTC_Current_Weekend_Analysis.html")
    print("Chart generated: BTC_Current_Weekend_Analysis.html")

if __name__ == "__main__":
    visualize_current_weekend()
