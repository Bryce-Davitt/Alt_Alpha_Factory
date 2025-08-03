import yfinance as yf
import pandas as pd
from datetime import datetime

TICKERS = ['AAPL', 'TSLA', 'AMZN', 'GME', 'AMC']

def ingest_yahoo_finance():
    all_data = []
    for ticker in TICKERS:
        ticker_obj = yf.Ticker(ticker)
        try:
            news = ticker_obj.news
            for item in news:
                # Some news may not have a 'providerPublishTime'
                date = datetime.utcfromtimestamp(item.get('providerPublishTime', 0)).date() if item.get('providerPublishTime') else None
                headline = item.get('title', '')
                if date and headline:
                    all_data.append({'date': date, 'ticker': ticker, 'headline': headline})
        except Exception as e:
            print(f"Error fetching news for {ticker}: {e}")
    return pd.DataFrame(all_data) 