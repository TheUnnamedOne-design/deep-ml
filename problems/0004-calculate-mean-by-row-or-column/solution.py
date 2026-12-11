import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    mat1=np.array(matrix)

    mat2=np.mean(mat1,axis=(1 if mode=='row' else 0))
    means=mat2.tolist()

    return means