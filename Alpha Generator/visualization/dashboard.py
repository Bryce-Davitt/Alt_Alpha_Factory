import streamlit as st
import pandas as pd
import os

st.title('Alternative Data Alpha Factory Dashboard')

# Try to load evaluation summary
if os.path.exists('evaluation_summary.csv'):
    df = pd.read_csv('evaluation_summary.csv')
    st.subheader('Sharpe Ratios by Ticker')
    st.bar_chart(df.set_index('ticker')['sharpe'])
else:
    st.warning('No evaluation_summary.csv found. Run the pipeline first.') 