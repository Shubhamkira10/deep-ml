def chance_of_total(total, sides_a, sides_b):
    output = 0
    total_combination = sides_a * sides_b
    for i in range(1, sides_a + 1):
        for j in range(1, sides_b + 1):
            if i+j == total:
                output +=1
    
    return output / total_combination