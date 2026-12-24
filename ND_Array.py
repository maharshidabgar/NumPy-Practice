# Pyhton List
py_list = [1, 2, 3, 4, 5]
print(py_list)

# 1D Array

import numpy as np

arr = np.array([45.2,2.5,63.4,78.5,65,3]) # Floating/Decimal Type Array
arr1 = np.array(["Fruits", "Animals", "Cities", "Movies"]) # String Array
int_1d_arr = np.array([7, 8, 9, 2])

print(arr)
print(arr1)
print(int_1d_arr)

# 2D Array

td_arr = np.array([[11, 12, 13], # int 2D Array
           [22, 33, 44]])

print(td_arr)

# Matrix OR MultiDimensional Array
md_arr = np.array([[1, 2, 3],
                   [4, 5, 6],
                   [7, 8, 9],
                   [10, 11, 12]])

print(md_arr)

# NP Array with Zeros
zeros_arr = np.zeros(5)
print(zeros_arr)

# With 1 
one_arr = np.ones((2, 3))
print(one_arr)

# Full Array with Any Specific Element
full_arr = np.full((4, 2), 7) # 3 Rows, 2 Columns with 7 Elements Fully Loaded
print(full_arr)

# Empty NP Array Creation
emp = np.empty(4)
print(emp)

'''Creating Sequences of Numbers 
 arrange(start, stop, step) '''

arng = np.arange(1, 10, 2) # Ending means 10 is not Included
print(arng)

# Create an Ientity Matrix

identity_matrix = np.eye(4)
print(identity_matrix)



