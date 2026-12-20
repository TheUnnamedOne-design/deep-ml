import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    # Your code here
    u=np.mean(data,axis=0)
    dev=np.std(data,axis=0)
    mn=np.min(data,axis=0)
    mx=np.max(data,axis=0)

    standardized_data=(data-u)/dev
    standardized_data=np.round(standardized_data,4)
    normalized_data=(data-mn)/(mx-mn)
    normalized_data=np.round(normalized_data,4)
    return standardized_data, normalized_data