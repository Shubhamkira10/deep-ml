import numpy as np
def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
    
    return ( np.linalg.det(matrix) , np.trace(matrix) )