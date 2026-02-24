#mean, var,std
import numpy as np

def calculate(numbers:list):
    #kiirja mátrix sorainak oszlopainak elemeinek átlagát,szórását stb
    
    if len(numbers)!=9:
        raise ValueError("List must contain nine numbers.")
    
    numbers=np.array(numbers)   #convert numpy array
    dimmat3=numbers.reshape(3,3) #create 3x3 matrix
    result={}       
    #operation type
    optype  = {
        'mean':dimmat3.mean,
        'variance':dimmat3.var,
        'standard deviation':dimmat3.std,
        'max':dimmat3.max,
        'min':dimmat3.min,
        'sum':dimmat3.sum}
    for key, value in optype.items():
        result[key]=[
            value(axis=0).tolist(),
            value(axis=1).tolist(),
            value().item()]
    return result


numbers = [0,1,2,3,4,5,6,7,8]
print(calculate(numbers))