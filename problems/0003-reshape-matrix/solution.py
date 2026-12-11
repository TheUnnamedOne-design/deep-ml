import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    mat1=np.array(a)

    if(mat1.shape[0]*mat1.shape[1]!=new_shape[0]*new_shape[1]):
        return []

    reshaped_matrix=mat1.reshape(new_shape[0],new_shape[1])

    return reshaped_matrix