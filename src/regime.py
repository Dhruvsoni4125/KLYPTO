from hmmlearn import hmm

def train_hmm(data, n_states=3):
    """Fits an HMM model to the provided feature dataframe."""
    model = hmm.GaussianHMM(n_components=n_states, covariance_type="diag", n_iter=1000)
    model.fit(data)
    return model