import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import ConvexHull

# 1. Create random points
points = np.random.rand(30, 2)  # 30 points in 2D

# 2. Compute Convex Hull
hull = ConvexHull(points)

# 3. Plot points
plt.scatter(points[:,0], points[:,1], color='blue', label='Points')

# 4. Plot convex hull boundary
for simplex in hull.simplices:
    plt.plot(points[simplex, 0], points[simplex, 1], 'r-')

# 5. Highlight hull vertices
plt.plot(points[hull.vertices,0], points[hull.vertices,1], 'go', label='Hull Vertices')

plt.title("Convex Hull Example")
plt.legend()
plt.show()
