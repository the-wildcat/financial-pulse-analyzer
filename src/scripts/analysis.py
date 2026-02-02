import pandas as pd
import os
import glob
import numpy as np

def analyze_risk_reward():
    """
    Reads processed data, calculates Volatility & Sharpe Ratio, 
    and saves a summary report.
    """
    processed_path = "data/processed"
    results = []

    # Get all csv files in the processed folder
    files = glob.glob(os.path.join(processed_path, "*.csv"))
    
    if not files:
        print("❌ No processed files found! Run processing.py first.")
        return

    print(f"📊 Analyzing {len(files)} stocks...")

    for file in files:
        # Extract Ticker from filename (e.g., 'data/processed\AAPL_processed.csv' -> 'AAPL')
        # Note: We handle both Windows (\) and Linux (/) separators just in case
        filename = os.path.basename(file)
        ticker = filename.replace("_processed.csv", "")
        
        df = pd.read_csv(file, index_col=0, parse_dates=True)
        
        # --- THE QUANT MATH ---
        
        # 1. Average Daily Return (Mean)
        mean_daily_return = df['Daily_Return'].mean()
        
        # 2. Annualized Return (Assume 252 trading days)
        annual_return = mean_daily_return * 252
        
        # 3. Daily Volatility (Standard Deviation)
        daily_std = df['Daily_Return'].std()
        
        # 4. Annualized Volatility (Risk)
        annual_volatility = daily_std * np.sqrt(252)
        
        # 5. Sharpe Ratio (Return / Risk) - Assuming Risk Free Rate = 0 for simplicity
        if annual_volatility == 0:
            sharpe_ratio = 0
        else:
            sharpe_ratio = annual_return / annual_volatility
        
        # ----------------------
        
        results.append({
            'Ticker': ticker,
            'Annual_Return': round(annual_return * 100, 2),     # In %
            'Volatility_Risk': round(annual_volatility * 100, 2), # In %
            'Sharpe_Ratio': round(sharpe_ratio, 2)
        })

    # Create a DataFrame for the report
    results_df = pd.DataFrame(results)
    
    # Sort by Best Risk-Adjusted Return (Sharpe Ratio)
    results_df = results_df.sort_values(by='Sharpe_Ratio', ascending=False)
    
    # Save Report
    results_df.to_csv("data/metrics.csv", index=False)
    
    print("\n🏆 --- FINAL REPORT --- 🏆")
    print(results_df)
    print("\n✅ Saved metrics to data/metrics.csv")

if __name__ == "__main__":
    analyze_risk_reward()