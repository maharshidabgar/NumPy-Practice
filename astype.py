# Changes the int into float & vice versa

import numpy as np

arr = np.array([1, 45, 7896])
print(arr.dtype)

flt_arr = arr.astype(float)
print(flt_arr.dtype)
print(flt_arr)