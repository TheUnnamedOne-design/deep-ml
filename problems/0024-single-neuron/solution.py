import math
import numpy as np

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    X=np.array(features)
    Y_t=np.array(labels)
    W=(np.array(weights)).T

    Z=np.matmul(X,W)+bias
    A=1/(1+np.exp(-Z))
    A=np.round(A,4)
    probabilities=A.tolist()
    mse=0
    for i in range(len(Y_t)):
        mse+=(A[i]-Y_t[i])**2
    mse/=len(Y_t)
    mse=round(mse,4)


    return probabilities, mse