import pandas as pd

def add_emas(df):
    """Adds Fast and Slow EMAs."""
    df['EMA_5'] = df['Close'].ewm(span=5, adjust=False).mean()
    df['EMA_15'] = df['Close'].ewm(span=15, adjust=False).mean()
    return df

def calculate_atm_strike(price):
    """Rounds price to nearest 50 for NIFTY."""
    return int(round(price / 50) * 50)