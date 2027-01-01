# show connected components
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components,dijkstra,floyd_warshall
arr = np.array([
    [0, 1, 2],
    [1, 0, 0],
    [2, 0, 0]
])

newarr=csr_matrix(arr)
# print(connected_components(newarr))

# #dijkstra algorithm
# print(dijkstra(newarr,return_predecessors=True,indices=0))

#floyd warshall algorithm
print(floyd_warshall(newarr))