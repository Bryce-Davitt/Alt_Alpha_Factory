# Alternative Data Alpha Factory

A modular pipeline for generating and evaluating alpha signals from alternative data sources (Reddit, Google Trends, Yahoo Finance).

## Features
- Data ingestion from Reddit, Google Trends, and Yahoo Finance
- Feature engineering (sentiment, volume, time features)
- Alpha signal generation and evaluation (IC, Sharpe, t-stat)
- SQLite storage
- Streamlit dashboard for visualization

## Data Sources
- **Reddit:** Requires API credentials (see below)
- **Google Trends:** No API key required
- **Yahoo Finance:** No API key required

## Setup
1. Clone the repo
2. `pip install -r requirements.txt`
3. Set up environment variables for Reddit API (see below)
4. Run the pipeline: `python main.py`
5. Launch dashboard: `streamlit run visualization/dashboard.py`

## Reddit API Credentials
1. Create a Reddit app at https://www.reddit.com/prefs/apps
2. Set environment variables:
   ```bash
   export REDDIT_CLIENT_ID='your_client_id'
   export REDDIT_CLIENT_SECRET='your_client_secret'
   export REDDIT_USER_AGENT='your_user_agent'
   ```
   Or create a `.env` file (not tracked by git):
   ```
   REDDIT_CLIENT_ID=your_client_id
   REDDIT_CLIENT_SECRET=your_client_secret
   REDDIT_USER_AGENT=your_user_agent
   ```

## Project Structure
- `data_ingestion/` — Data collection modules
- `feature_engineering/` — Feature extraction scripts
- `signal_generation/` — Alpha factor construction
- `evaluation/` — Signal evaluation and ranking
- `visualization/` — Streamlit dashboard
- `storage/` — Database interface
- `main.py` — Pipeline entry point

## Notes
- All data sources use real, live data
- For more data sources, add new modules in `data_ingestion/` and update the pipeline 