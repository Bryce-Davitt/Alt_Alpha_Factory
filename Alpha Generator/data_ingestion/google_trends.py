from pytrends.request import TrendReq
import pandas as pd
from datetime import datetime

TICKERS = ['AAPL', 'TSLA', 'AMZN', 'GME', 'AMC']


def ingest_google_trends():
    pytrends = TrendReq()
    all_data = []
    for ticker in TICKERS:
        kw_list = [ticker + ' stock']
        pytrends.build_payload(kw_list, timeframe='today 3-m')
        df = pytrends.interest_over_time()
        if not df.empty:
            for date, row in df.iterrows():
                all_data.append({
                    'date': date.date(),
                    'ticker': ticker,
                    'trend_score': row[kw_list[0]]
                })
    return pd.DataFrame(all_data) 