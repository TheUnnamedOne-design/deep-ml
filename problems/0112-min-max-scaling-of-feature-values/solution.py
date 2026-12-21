import numpy as np
def min_max(x: list[float]) -> list[float]:
    """
    Perform Min-Max normalization to scale values to [0, 1].
    
    Args:
        x: A list of numerical values
    
    Returns:
        A new list with values normalized to [0, 1]
    """
    # Your code here
    X=np.array(x)
    X=(X-np.min(X))/(np.max(X)-np.min(X))
    return X.tolist()
    pass