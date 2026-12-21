# import numpy as np # we have shortcut method so we will np always
from math import pow


def arange(start, stop, step=1):
    values = []
    current = start
    while (step > 0 and current < stop) or (step < 0 and current > stop):
        values.append(current)
        current += step
    return values


def linspace(start, stop, count):
    if count <= 0:
        return []
    if count == 1:
        return [float(start)]
    step = (stop - start) / (count - 1)
    return [start + index * step for index in range(count)]


def logspace(start, stop, count):
    return [pow(10, value) for value in linspace(start, stop, count)]


def zeros(count):
    return [0.0] * count


def ones(count):
    return [1.0] * count


def full(count, value):
    return [value] * count
 #now we wont to write anythin just coll any numpy function

# val= array([1,2.5,'a',45]) # in numpy we can make homogenous  array or multiple datatype but i will onver aray into strings
# # val=array([1,2.5,'a',45],float) #we can give dataset

# for v in val:
#     print(v,end=" ")
    
# print(val.dtype)

# for making hetergen  ous dataset use LIST


#LINSPACE for making array in shortcut

val= linspace(10,20,11)
for v in val:
    print(v ,end=" ")
    
# ARANGE for spacing array
val=arange(10,20,3)
for v in val:
    print(v ,end=" ")
    
val=logspace(10,20,3)
for v in val:
    print(v ,end=" ")
    
val= zeros(10)
for v in val:
    print(v ,end=" ")
val= ones(10)
for v in val:
    print(v ,end=" ")
val= full(10,5)
for v in val:
    print(v ,end=" ")
    