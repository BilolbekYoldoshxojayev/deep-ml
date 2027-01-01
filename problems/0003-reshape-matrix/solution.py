import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method

    num = len(a)*len(a[0])
    c,b = new_shape
    if c*b != num:
        return []
    
    all = []
    for x in a:
        for y in x:
            all.append(y)
    
    reshaped_matrix = []

    ind = 0
    for in1 in range(c):
        tmp = []
        for in2 in range(b):
            tmp.append(all[ind])
            ind+=1
        reshaped_matrix.append(tmp)

    return reshaped_matrix