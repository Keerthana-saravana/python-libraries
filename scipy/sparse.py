import numpy as np
from scipy.sparse import csr_matrix
#csr matrix -convert normal array to sparse matrix
# arr=np.array([0,0,0,1,2,0,0,3,0])
# matrix=csr_matrix(arr)
# print(matrix)

#display only non zero values
arr=np.array([
    [0,0,1],
    [1,0,0],
    [2,0,4]
])
mat=csr_matrix(arr)
# print(mat.data)
# print(mat.count_nonzero())
# mat.eliminate_zeros()
# print(mat)
#combining duplicate entries at same row and column pos by adding their values
# mat.sum_duplicates()
# print(mat)

#tocsc- convert csr to csc(compressed col matrix)
new=mat.tocsc()
print(new)