def match(taste, movie):
    score = [0] * len(taste)
    for i in range(len(taste)):
        score[i] = movie[i] * taste[i]
    
    return sum(score)