def average_speed(speeds):
    sum = 0
    for i in range(len(speeds)):
        sum += 1/speeds[i]
    
    return len(speeds) / sum
