# Requirements
# pip install yfinance pandas

import yfinance as yf
import pandas as pd

def download_adj_close_prices(tickers, start_date, end_date):
    """
    Downloads daily adjusted close prices for a list of tickers and compiles them into a single DataFrame.
    """
    
    print(f"Downloading data for: {', '.join(tickers)}...")
    try:
        end_date_inclusive = pd.to_datetime(end_date) + pd.Timedelta(days=1)
        
        data = yf.download(
            tickers,
            start=start_date,
            end=end_date_inclusive.strftime('%Y-%m-%d'),
            progress=False 
        )
        
        if data.empty:
            print("No data downloaded. Check tickers and date range.")
            return None

        # Create an empty DataFrame to store the final prices.
        compiled_prices = pd.DataFrame(index=data.index)
        
        # Determine which tickers to use 'Adj Close' for and which to use 'Close'.
        for ticker in tickers:
            # Check if 'Adj Close' column exists for the ticker.
            if ('Adj Close', ticker) in data.columns:
                compiled_prices[ticker] = data['Adj Close'][ticker]
            else:
                # Fallback to 'Close' for tickers without 'Adj Close' (e.g., indexes, currencies).
                print(f"Note: '{ticker}' has no 'Adj Close' column. Using 'Close' price instead.")
                if ('Close', ticker) in data.columns:
                    compiled_prices[ticker] = data['Close'][ticker]
                else:
                    # Handle cases where even 'Close' is missing.
                    print(f"Error: No 'Close' or 'Adj Close' data found for '{ticker}'. Skipping.")

        # Ensure the DataFrame is sorted by date.
        compiled_prices = compiled_prices.sort_index(ascending=True)

        # Drop rows where any ticker has a missing value.
        compiled_prices.dropna(how='any', inplace=True)
        
        if compiled_prices.empty:
            print("No usable data after cleaning. All rows were dropped.")
            return None

        print("Data download and compilation successful.")
        return compiled_prices

    except Exception as e:
        print(f"An error occurred: {e}")
        return None


# --- SCRIPT EXECUTION ---
if __name__ == "__main__":
    # 1. Define your financial tickers and date range
    # Note: S&P 500 index on Yahoo Finance is '^GSPC'
    #       SGD/USD currency pair is 'SGDUSD=X'
    financial_tickers = ['^SPX', 'SGDUSD=X', 'GLD', 'TSLA']
    start = '2010-07-01'
    end = '2025-07-31'

    # Set pandas display option to show floats in 6 d.p.
    pd.set_option('display.float_format', '{:.6f}'.format)
    
    # 2. Call the function to get the data

    compiled_prices = download_adj_close_prices(financial_tickers, start, end)

    # 3. Display the results
    if compiled_prices is not None:
        print("\n--- Compiled Adjusted Close Prices ---")
        
        # Display the first 5 rows (oldest dates)
        print("\nOldest Data:")
        print(compiled_prices.head())

        # Display the last 5 rows (latest dates)
        print("\nLatest Data:")
        print(compiled_prices.tail())

    # 4. Save the compiled data to a CSV file
    compiled_prices.to_csv('daily_adjusted_prices.csv')
    print("\nData successfully saved to 'daily_adjusted_prices.csv'")