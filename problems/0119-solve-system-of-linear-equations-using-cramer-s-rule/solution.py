import numpy as np

def cramers_rule(A, b):
    
    determinant = np.linalg.det(A)

    n = len(A)

    if abs(determinant) < 1e-10:
        return -1

    result = []

    for j in range(n):
        temp = [ row[:] for row in A]

        for i in range(n):
            temp[i][j] = b [i]

        det = np.linalg.det(temp)

        result.append(det/determinant)

    return result  