def worth(rewards, patience):
    total = 0

    for t in range(len(rewards)):
        total += rewards[t] * ( patience ** t) 
    
    return total