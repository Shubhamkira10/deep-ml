import numpy as np

def recall(y_true, y_pred):
    TP = FN = 0
    for i in range(len(y_true)):
        if y_true[i] == 1 and y_pred[i] == 1:
            TP+= 1
        
        elif y_true[i] == 1 and y_pred[i] == 0:
            FN += 1
        
        else:
            pass
    
    if TP + FN == 0:
        return 0.0
    
    return TP / ( TP + FN)