import pandas as pd

def engineer_time_features(df):
    if 'trend_score' in df.columns:
        df = df.sort_values(['ticker', 'date'])
        df['trend_score_rolling'] = df.groupby('ticker')['trend_score'].transform(lambda x: x.rolling(3, min_periods=1).mean())
        return df[['date', 'ticker', 'trend_score', 'trend_score_rolling']]
    else:
        return df 