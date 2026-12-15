import numpy as np
def shadow(arrow, direction):
    arrow = np.array(arrow, dtype=float)
    direction = np.array(direction, dtype=float)

    magnitude = np.linalg.norm(direction)

    # if magnitude == 0:
    #     return 
    
    return np.dot(arrow, direction) / magnitude