import numpy as np
# arr=np.array([1,2,4,5,6])
# x=arr.copy()
# x[0]=32
# print(x)
# arr=np.array([1,2,4,5,6])
# x=arr.view()
# x[0]=32
# print(x)
# print(arr)
# arr=np.array([1,2,4,5,6])
# x=arr.copy()
# x[0]=67
# print(x)
# print(arr)



# arr = np.array([1, 2, 3, 4, 5])

# x = arr.copy()
# y = arr.view()

# print(x.base)
# print(y.base)

# arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])

# print(arr.shape)

arr = np.array([[1, 2, 3, 4, 5, 6],[ 7, 8, 9, 10, 11, 12]])

newarr = arr.reshape(-1)

print(newarr)