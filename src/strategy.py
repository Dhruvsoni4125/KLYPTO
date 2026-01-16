def generate_signals(df, bull_regime):
    """Generates signals based on EMA cross and HMM regime."""
    df['Signal'] = 0
    df.loc[(df['EMA_5'] > df['EMA_15']) & (df['Regime'] == bull_regime), 'Signal'] = 1
    return df