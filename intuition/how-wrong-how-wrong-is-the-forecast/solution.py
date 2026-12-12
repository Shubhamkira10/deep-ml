def wrongness(forecast, actual):
    error = 0
    for i in range(len(actual)):
        error += (actual[i] - forecast[i]) ** 2
    
    return error / len(actual)