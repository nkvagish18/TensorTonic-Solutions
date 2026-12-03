import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.array(X,dtype = float)
    mean = np.mean(X,axis = 0)
    X_centered = X - mean
    N = X.shape[0]
    cov_matrix = np.dot(X_centered.T,X_centered)/(N-1)
    return cov_matrix