import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    X_arr = np.array(X, dtype=float)
    N = X_arr.shape[0]
    
    mu = np.mean(X_arr, axis=0)
    X_c = X_arr - mu
    
    return (X_c.T @ X_c) / (N - 1)