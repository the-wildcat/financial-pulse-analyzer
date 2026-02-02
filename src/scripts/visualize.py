import pandas as pd
import plotly.graph_objects as go
import os
import glob

def create_dashboard():
    """
    Reads processed data and generates interactive HTML charts.
    """
    processed_path = "data/processed"
    # We will create a new folder for our charts
    charts_path = "data/charts"
    os.makedirs(charts_path, exist_ok=True)

    files = glob.glob(os.path.join(processed_path, "*.csv"))
    
    if not files:
        print("❌ No data found to visualize!")
        return

    print(f"🎨 Generating charts for {len(files)} stocks...")

    for file in files:
        # Get Ticker Name
        filename = os.path.basename(file)
        ticker = filename.replace("_processed.csv", "")
        
        # Load Data
        df = pd.read_csv(file, index_col=0, parse_dates=True)
        
        # --- CHART 1: Stock Price (Line Chart) ---
        fig_price = go.Figure()
        fig_price.add_trace(go.Scatter(
            x=df.index, 
            y=df['Close'], 
            mode='lines', 
            name=f'{ticker} Price',
            line=dict(color='#00CC96', width=2)
        ))
        
        fig_price.update_layout(
            title=f"{ticker} - Stock Price History",
            xaxis_title="Date",
            yaxis_title="Price (USD)",
            template="plotly_dark"  # Professional Dark Mode
        )
        
        # Save as HTML (Interactive)
        price_file = os.path.join(charts_path, f"{ticker}_price_chart.html")
        fig_price.write_html(price_file)
        
        # --- CHART 2: Daily Returns (Distribution/Risk) ---
        fig_risk = go.Figure()
        fig_risk.add_trace(go.Histogram(
            x=df['Daily_Return'],
            nbinsx=50,
            name='Returns',
            marker_color='#EF553B',
            opacity=0.75
        ))
        
        fig_risk.update_layout(
            title=f"{ticker} - Risk Profile (Daily Returns)",
            xaxis_title="Daily Return",
            yaxis_title="Frequency",
            template="plotly_dark"
        )
        
        # Save as HTML
        risk_file = os.path.join(charts_path, f"{ticker}_risk_chart.html")
        fig_risk.write_html(risk_file)
        
        print(f"✅ Generated charts for {ticker} in {charts_path}")

if __name__ == "__main__":
    create_dashboard()