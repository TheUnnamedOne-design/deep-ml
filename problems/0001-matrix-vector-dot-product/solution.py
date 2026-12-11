import numpy as np
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.

    mat1=np.array(a)
    mat2=np.array(b)

    if(mat1.ndim!=2 and mat2.ndim!=2):
        return -1;
    if(mat1.shape[1]!=mat2.shape[0]):
        return -1


    mat3=np.matmul(mat1,mat2)
    matlist=mat3.tolist()
    return matlist

    pass