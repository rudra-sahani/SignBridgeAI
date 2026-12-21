import numpy as np

points = np.random.rand(21, 3)

shifted_points = points - points[0]
print(shifted_points.shape)
print(shifted_points[0])

lengths = np.linalg.norm(points[9, :2] - points[0, :2])
print(lengths)

def normalize(points):
    shifted = points - points[0]
    lengths = np.linalg.norm(points[9, :2] - points[0, :2])
    normalized = shifted / lengths
    return normalized.flatten()
print(normalize(points).shape)

print(
    np.allclose(
        normalize(points),
        normalize(points * 5)
    )
)