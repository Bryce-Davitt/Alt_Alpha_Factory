import pandas as pd

def generate_factors(df):
    # Combine available features into a simple alpha
    features = [col for col in df.columns if col not in ['date', 'ticker']]
    df['alpha'] = df[features].sum(axis=1)
    return df[['date', 'ticker', 'alpha']] 