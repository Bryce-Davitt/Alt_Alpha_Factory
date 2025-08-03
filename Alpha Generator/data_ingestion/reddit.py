import praw
import pandas as pd
from datetime import datetime
import os

# Use environment variables for Reddit API credentials
REDDIT_CLIENT_ID = os.getenv('REDDIT_CLIENT_ID', 'YOUR_CLIENT_ID')
REDDIT_CLIENT_SECRET = os.getenv('REDDIT_CLIENT_SECRET', 'YOUR_CLIENT_SECRET')
REDDIT_USER_AGENT = os.getenv('REDDIT_USER_AGENT', 'YOUR_USER_AGENT')

# Example: fetch posts from r/stocks mentioning tickers
TICKERS = ['AAPL', 'TSLA', 'AMZN', 'GME', 'AMC']


def ingest_reddit(limit=100):
    # Check if credentials are properly set
    if REDDIT_CLIENT_ID == 'YOUR_CLIENT_ID' or REDDIT_CLIENT_SECRET == 'YOUR_CLIENT_SECRET':
        print("Warning: Reddit API credentials not set. Please set environment variables:")
        print("REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, REDDIT_USER_AGENT")
        return pd.DataFrame()  # Return empty DataFrame if credentials not set
    
    reddit = praw.Reddit(client_id=REDDIT_CLIENT_ID,
                         client_secret=REDDIT_CLIENT_SECRET,
                         user_agent=REDDIT_USER_AGENT)
    subreddit = reddit.subreddit('stocks')
    posts = []
    for submission in subreddit.new(limit=limit):
        text = submission.title + ' ' + submission.selftext
        for ticker in TICKERS:
            if ticker in text:
                posts.append({
                    'date': datetime.utcfromtimestamp(submission.created_utc).date(),
                    'ticker': ticker,
                    'text': text
                })
    return pd.DataFrame(posts) 