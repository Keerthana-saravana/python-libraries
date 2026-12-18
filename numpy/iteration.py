# import numpy as np
# arr=np.array([[1,2,4],[5,6,7]])
# for x in arr:
#     for y in x:
#         print(y)

# arr=np.array([[[1,2,3],[4,5,6],[7,8,9],[12,34,23]]])
# for x in arr:
#     for  y in x:
#         for z in y:
#             print(z)

# for x in np.nditer(arr):
#     print(x)

# import numpy as np
# arr=np.array([1,2,3])
# for x in np.nditer(arr,flags=['buffered'],op_dtypes=['S']):
#     print(x)


# import numpy as np
# arr=np.array([[1,2,3,4],[5,6,7,8]])
# for x in np.nditer(arr[:,::2]):
#     print(x)

import numpy as np
arr=np.array([[1,2,3,4],[6,7,8,9]])
for idx,x in np.ndenumerate(arr):
    print(idx,x)