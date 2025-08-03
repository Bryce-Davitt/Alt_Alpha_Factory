import pandas as pd
import numpy as np

def evaluate_factors(df):
    summary = df.groupby('ticker')['alpha'].agg(['mean', 'std'])
    summary['sharpe'] = summary['mean'] / summary['std'].replace(0, np.nan)
    return summary.reset_index() 