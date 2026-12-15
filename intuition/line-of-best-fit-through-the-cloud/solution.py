def best_slope(xs, ys):
    upp = 0
    down = 0
    for i in range(len(xs)):
        upp += xs[i] * ys[i]
        down += xs[i] ** 2
    
    if down == 0:
        return 0
    
    return upp / down 
