import math

def sigmoid(z: float) -> float:
    #Your code here
    g=1/(1+math.exp(-z))
    return g
    return result