import numpy as np

def accuracy_score(y_true, y_pred):
    # Your code here
    correct=0
    for i in range(len(y_true)):
        if(y_true[i]==y_pred[i]):
            correct+=1
    ans=correct/len(y_true)
    return ans
    pass