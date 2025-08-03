from textblob import TextBlob
import pandas as pd

def engineer_nlp_features(df):
    if 'text' in df.columns:
        df['sentiment'] = df['text'].apply(lambda x: TextBlob(x).sentiment.polarity)
    elif 'ceo_sentiment' in df.columns:
        df['sentiment'] = df['ceo_sentiment']
    else:
        df['sentiment'] = 0
    return df[['date', 'ticker', 'sentiment']] 