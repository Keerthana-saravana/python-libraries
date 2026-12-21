# import numpy as np
# arr=np.arange(1,10)
# print(np.log2(arr))

# #base10
# import numpy as np
# arr=np.arange(1,10)
# print(np.log10(arr))

from math import log
import numpy as np

nplog = np.frompyfunc(log, 2, 1)

print(nplog(100, 15))