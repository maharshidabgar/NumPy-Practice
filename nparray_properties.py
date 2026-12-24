# Shape of Array

import numpy as np

arr_2d = np.array([[1, 2, 3],
                  [4, 5, 6],])

print(arr_2d.shape)

# Size of Array

arr = np.array([[11, 12, 13], [14, 15, 16], [17, 18, 19]])

print(arr.size)

# Number of Dimension - ndim

arr_1d = np.array([1, 2, 3])

arr_2dd = np.array([[45, 46, 47, 11], 
                   [48, 49, 56, 55]])

arr_3d = np.array([
                  [[4, 5, 6], [7, 8, 9]], 
                  [[11, 12, 13],[14, 15, 16]],
                  [[58, 68, 92], [69, 79, 89]]
                  ])

print(arr_1d.ndim)
print(arr_2d.ndim)
print(arr_3d.ndim)

# Data Type of Element - dtype of array is <u6 means maximum string length

dt_arr = np.array(["Apple", "Banana", "Mango"])
print(dt_arr.dtype)






 