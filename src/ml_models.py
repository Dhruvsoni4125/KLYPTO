from xgboost import XGBClassifier

def get_xgb_gatekeeper():
    """Returns a pre-configured XGBoost model."""
    return XGBClassifier(n_estimators=100, max_depth=3, learning_rate=0.1)