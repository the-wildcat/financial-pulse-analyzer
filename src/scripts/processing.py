import pandas as pd
import os

def load_and_process_data(tickers):
    """
    Reads raw data, cleans it (removes metadata rows), calculates returns, 
    and saves to processed folder.
    """
    raw_path = "data/raw"
    processed_path = "data/processed"
    
    # Ensure processed directory exists
    os.makedirs(processed_path, exist_ok=True)

    for ticker in tickers:
        try:
            # 1. Load Data
            input_file = os.path.join(raw_path, f"{ticker}_raw.csv")
            # Load CSV. Note: yfinance CSVs often have weird headers, so we load everything first.
            df = pd.read_csv(input_file, index_col=0)
            
            # --- CLEANING STEP (The Fix) ---
            # The 'Close' column might contain strings like "AAPL" from the header rows.
            # We force it to be numeric. Any text turns into NaN (Not a Number).
            df['Close'] = pd.to_numeric(df['Close'], errors='coerce')
            
            # Now drop the rows that became NaN (the metadata rows)
            df.dropna(subset=['Close'], inplace=True)
            
            # Convert the index to Datetime now that junk is gone
            df.index = pd.to_datetime(df.index)
            # -------------------------------

            # 2. Sort by date (Oldest to Newest)
            df = df.sort_index()
            
            # 3. Calculate Daily Return (Percentage Change)
            # Formula: (Price_Today - Price_Yesterday) / Price_Yesterday
            df['Daily_Return'] = df['Close'].pct_change()

            # 4. Drop the first row (NaN due to no "yesterday")
            df.dropna(inplace=True)
            
            # 5. Save Processed Data
            output_file = os.path.join(processed_path, f"{ticker}_processed.csv")
            df.to_csv(output_file)
            print(f"✅ Processed {ticker}: Created 'Daily_Return' column.")
            
        except Exception as e:
            print(f"❌ Error processing {ticker}: {e}")

if __name__ == "__main__":
    STOCKS = ['AAPL', 'TSLA', 'NVDA']
    load_and_process_data(STOCKS)