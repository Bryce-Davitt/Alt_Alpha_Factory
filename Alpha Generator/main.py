from data_ingestion.reddit import ingest_reddit
from data_ingestion.google_trends import ingest_google_trends
from data_ingestion.yahoo_finance import ingest_yahoo_finance
from feature_engineering.nlp_features import engineer_nlp_features
from feature_engineering.time_features import engineer_time_features
from signal_generation.factors import generate_factors
from evaluation.metrics import evaluate_factors
from storage.db import init_db

if __name__ == "__main__":
    # Initialize database
    init_db()

    # Ingest data
    reddit_df = ingest_reddit()
    trends_df = ingest_google_trends()
    yahoo_df = ingest_yahoo_finance()

    # Feature engineering
    reddit_features = engineer_nlp_features(reddit_df)
    trends_features = engineer_time_features(trends_df)
    yahoo_features = engineer_nlp_features(yahoo_df)

    # Combine features
    # (For demo, just concatenate)
    import pandas as pd
    all_features = pd.concat([reddit_features, trends_features, yahoo_features], axis=0, ignore_index=True)

    # Generate alpha factors
    factors = generate_factors(all_features)

    # Evaluate factors
    evaluation = evaluate_factors(factors)

    # Save evaluation summary for dashboard
    evaluation.to_csv('evaluation_summary.csv', index=False)

    print("Evaluation Results:\n", evaluation)
    print("Run 'streamlit run visualization/dashboard.py' to view dashboard.") 