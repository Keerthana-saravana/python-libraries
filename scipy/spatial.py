# import numpy as np
# from scipy.spatial import Delaunay
# import matplotlib.pyplot as plt
# points = np.array([
#     [2, 4],
#     [3, 4],
#     [3, 0],
#     [2, 2],
#     [4, 1]
# ])
# simplices=Delaunay(points).simplices
# plt.triplot(points[:,0],points[:,1],simplices)
# plt.scatter(points[:,0],points[:,1],color="red")
# plt.show()

#convex hull
# import numpy as np
# from scipy.spatial import ConvexHull
# import matplotlib.pyplot as plt

# points = np.array([
#     [2, 4],
#     [3, 4],
#     [3, 0],
#     [2, 2],
#     [4, 1],
#     [1, 2],
#     [5, 0],
#     [3, 1],
#     [1, 2],
#     [0, 2]
# ])
# hull=ConvexHull(points)
# hull_points=hull.simplices
# plt.scatter(points[:,0],points[:,1])
# for simplex in hull_points:
#     plt.plot(points[simplex,0],points[simplex,1],"k-")
# plt.show()

#kdtree-to find nearest neighbour

# from scipy.spatial import KDTree
# points = [
#     (1, -1),
#     (2, 3),
#     (-2, 3),
#     (2, -3)
# ]
# kdtree=KDTree(points)
# res=kdtree.query((1,1))
# print(res)

#cityblock or manhattan distance
# from scipy.spatial.distance import cityblock
# p1=(1,0)
# p2=(10,4)
# res=cityblock(p1,p2)
# print(res)

#cosine distance
#use cosine() function
from scipy.spatial.distance import cosine
p1=(1,0)
p2=(10,2)
res=cosine(p1,p2)
print(res)