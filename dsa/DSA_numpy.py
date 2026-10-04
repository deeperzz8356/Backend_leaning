# import numpy as np # we have shortcut method so we will np always
from numpy import arange, array, full, linspace, logspace, ones, zeros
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
    