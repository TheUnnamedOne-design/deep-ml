import numpy as np
def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    mat1=np.array(matrix)
    mat1=scalar*mat1
    return mat1.tolist()
    pass