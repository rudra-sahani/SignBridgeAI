import numpy as np

points=np.random.rand(10,3)
relative_points= points-points[0]
print(relative_points.shape)
print(relative_points[0]) 

lengths=np.linalg.norm(points[8,:2]-points[0,:2])
print(lengths)
 
def normalize(points):
    relative = points-points[0]
    lengths=np.linalg.norm(points[8,:2]-points[0,:2])
    normalized=relative/lengths
    return normalized.flatten()
print(normalize(points).shape)
 
print(
    np.allclose(
        normalize(points),
        normalize(points * 5)
    )
)