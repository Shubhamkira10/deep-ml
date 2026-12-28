def pass_at_k(tries, correct, k):
    incorrect = tries - correct
    prob = 1.0
    for i in range(k):
        prob *= (incorrect - i) / (tries - i)
    
    return 1 - prob