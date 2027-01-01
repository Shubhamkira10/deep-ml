import math
def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    n = len(factors) 

    if n == 0:
        return 0.0

    products = math.prod(factors) 
    return products ** (1/n)