import math
import numpy as np

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    S = np.array(scores, dtype=float)
    exp_S = np.exp(S - np.max(S))
    soft = exp_S / np.sum(exp_S)
    return soft.tolist()
    pass