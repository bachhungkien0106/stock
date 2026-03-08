import yfinance as yf
import argparse
import pandas as pd
from datetime import datetime

def fetch_data(ticker, period="1mo"):
    """Fetch raw data using yfinance."""
    print(f"Fetching data for {ticker} over {period}...")
    try:
        # Tickers with =F or specific indices don't need .VN
        # Try different suffixes for VN stocks on Yahoo Finance
        suffixes = [".HM", ".VN", ""]
        hist = pd.DataFrame()
        final_ticker = ticker
        
        for s in suffixes:
            if any(x in ticker for x in ["=F", "^", "="]):
                yf_ticker = ticker
            else:
                yf_ticker = f"{ticker}{s}"
            
            try:
                stock = yf.Ticker(yf_ticker)
                hist = stock.history(period=period)
                if not hist.empty:
                    final_ticker = yf_ticker
                    break
            except:
                continue

        if hist.empty:
            print(f"Error: No data found for {ticker} with any standard suffix.")
            return None
        
        return hist
        
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

def analyze_correlation(ticker1, ticker2, period="1y"):
    """Analyze correlation between two tickers."""
    print(f"Analyzing correlation between {ticker1} and {ticker2}...")
    data1 = fetch_data(ticker1, period)
    data2 = fetch_data(ticker2, period)
    
    if data1 is None or data2 is None:
        return
        
    # Align dates
    df = pd.DataFrame({ticker1: data1['Close'], ticker2: data2['Close']}).dropna()
    correlation = df.corr().iloc[0, 1]
    
    print("-" * 30)
    print(f"Correlation ({period}): {correlation:.2f}")
    if correlation > 0.7:
        print("Result: Strong positive correlation. Global price DRIVES local stock.")
    elif correlation < 0.3:
        print("Result: Low correlation. Local price may be REGULATED or delayed.")
    else:
        print("Result: Moderate correlation.")
    print("-" * 30)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fetch and analyze stock metrics.")
    parser.add_argument("ticker", type=str, help="Stock ticker or Benchmark (e.g., GAS, NG=F)")
    parser.add_argument("--compare", type=str, help="Ticker to compare with (e.g., NG=F)")
    parser.add_argument("--period", type=str, default="1mo", help="Data period (e.g., 1mo, 1y)")
    
    args = parser.parse_args()
    
    if args.compare:
        analyze_correlation(args.ticker, args.compare, args.period)
    else:
        hist = fetch_data(args.ticker, args.period)
        if hist is not None:
            current_price = hist['Close'].iloc[-1]
            past_price = hist['Close'].iloc[0]
            change_pct = ((current_price - past_price) / past_price) * 100
            print("-" * 30)
            print(f"Ticker: {args.ticker}")
            print(f"Current: {current_price:.2f} | Change: {change_pct:.2f}%")
            print("-" * 30)
