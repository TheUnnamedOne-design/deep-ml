import numpy as np

def to_categorical(x, n_col=None):
    # Your code here
    if(n_col is None):
        n_col=np.max(x)+1
    categorical = np.array([[0 for _ in range(n_col)] for _ in range(len(x))])
    for i,n in enumerate(x):
        categorical[i][n]=1
    return categorical
    pass