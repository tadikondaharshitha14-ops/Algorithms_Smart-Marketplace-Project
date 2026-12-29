import math

print("SESSION 21: KD TREE AND BALL TREE")
print("--------------------------------")

points = [(30, 40), (5, 25), (10, 12),
          (70, 70), (50, 30), (35, 45)]

query = (10, 15)

# Euclidean Distance
def distance(p1, p2):
    return math.sqrt(
        (p1[0] - p2[0])**2 +
        (p1[1] - p2[1])**2
    )

# Build KD Tree
def build_kd(points, depth=0):
    if not points:
        return None

    axis = depth % 2
    points = sorted(points, key=lambda p: p[axis])
    mid = len(points) // 2

    return {
        "point": points[mid],
        "left": build_kd(points[:mid], depth + 1),
        "right": build_kd(points[mid+1:], depth + 1)
    }

# Build Ball Tree
def build_ball(points):
    center = (
        sum(p[0] for p in points) / len(points),
        sum(p[1] for p in points) / len(points)
    )

    radius = max(distance(p, center) for p in points)

    return {"center": center, "radius": radius}

kd = build_kd(points)
ball = build_ball(points)

nearest = min(points, key=lambda p: distance(p, query))

print("KD Tree Root:", kd["point"])
print("Ball Tree Center:", ball["center"])
print("Ball Tree Radius:", round(ball["radius"], 2))
print("Query Point:", query)
print("Nearest Point:", nearest)
print("Distance:", round(distance(nearest, query), 2))
print("--------------------------------")