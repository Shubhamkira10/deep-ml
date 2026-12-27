import math
def spread(values):
    mean = sum(values) / len(values)
    var = 0

    for i in range(len(values)):
        var += (values[i] - mean) ** 2

    var = ( var/len(values))
    sd = math.sqrt(var)
    return sd