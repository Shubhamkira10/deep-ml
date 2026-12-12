import numpy as np

def scores(movies, taste):
    score = []

    for i in range(len(movies)):
        total = 0
        for j in range(len(taste)):
            total += movies[i][j] * taste[j]

        score.append(total)
    return score

