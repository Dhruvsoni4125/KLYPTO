import mibian

def calculate_greeks_row(row, risk_free=6.5, days=5):
    """Calculates Greeks for a single row of data."""
    try:
        c = mibian.BS([row['Close'], row['ATM_Strike'], risk_free, days], volatility=row['IV_CE']*100)
        p = mibian.BS([row['Close'], row['ATM_Strike'], risk_free, days], volatility=row['IV_PE']*100)
        return {
            'Delta_CE': c.callDelta, 'Delta_PE': p.putDelta,
            'Gamma': c.gamma, 'Vega': c.vega, 'Theta_CE': c.callTheta
        }
    except:
        return {'Delta_CE': 0, 'Delta_PE': 0, 'Gamma': 0, 'Vega': 0, 'Theta_CE': 0}