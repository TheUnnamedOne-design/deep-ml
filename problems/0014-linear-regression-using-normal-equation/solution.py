import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    X_mat = np.array(X, dtype=float)
    y_vec = np.array(y, dtype=float)
    
    # Normal equation: theta = (X^T * X)^(-1) * X^T * y
    theta = np.linalg.inv(X_mat.T @ X_mat) @ X_mat.T @ y_vec
    
    # Round to 4 decimal places and convert back to a standard Python list
    return np.round(theta, 4).tolist()