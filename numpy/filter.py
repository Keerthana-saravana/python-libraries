import numpy as np
# arr=np.array([23,53,76,96])
# x=[True,False,False,True]
# newarr=arr[x]
# print(newarr)

arr=np.array([32,66,96,45])
filter_arr=[]
for x in arr:
    if x>42:
        filter_arr.append(True)
    else:
        filter_arr.append(False)
newarr=arr[filter_arr]
print(newarr)
print(filter_arr)