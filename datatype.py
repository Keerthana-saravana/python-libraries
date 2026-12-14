import numpy as np

arr = np.array([1, 2, 3, 4], dtype='S')

print(arr)
print(arr.dtype)

arr=np.array([1.2,0,4.5])
newarr=arr.astype(bool)
print(newarr)