import yfinance as yf
import pandas as pd
import os

def download_stock_data(tickers, period="2y"):
    """
    Downloads historical daily stock data and saves it to data/raw/
    """
    raw_path = "data/raw"
    
    # Ensure directory exists
    if not os.path.exists(raw_path):
        os.makedirs(raw_path)
        print(f"Created directory: {raw_path}")

    for ticker in tickers:
        print(f"🚀 Ingesting: {ticker}...")
        try:
            # Fetch data using yfinance
            data = yf.download(ticker, period=period, interval="1d")
            
            if data.empty:
                print(f"⚠️ No data found for {ticker}")
                continue
                
            # Save to CSV
            file_name = f"{ticker}_raw.csv"
            data.to_csv(os.path.join(raw_path, file_name))
            print(f"✅ Saved {ticker} to {raw_path}/{file_name}")
            
        except Exception as e:
            print(f"❌ Failed to download {ticker}: {e}")

if __name__ == "__main__":
    # Define our target universe
    STOCKS = ['AAPL', 'TSLA', 'NVDA']
    download_stock_data(STOCKS)