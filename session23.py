import math

print("SESSION 23: IVF, PQ, OPQ AND RESIDUAL")
print("--------------------------------")

products = {
    "Laptop": [0.8, 0.6],
    "Mobile": [0.5, 0.4],
    "Tablet": [0.7, 0.5],
    "Watch": [0.2, 0.3]
}

query = [0.75, 0.55]

def distance(a, b):
    return math.sqrt(sum(
        (x - y)**2 for x, y in zip(a, b)
    ))

# IVF: Group products into clusters
clusters = {
    "Cluster 1": ["Laptop", "Tablet"],
    "Cluster 2": ["Mobile", "Watch"]
}

center1 = [0.75, 0.55]
center2 = [0.35, 0.35]

# Select nearest cluster
if distance(query, center1) < distance(query, center2):
    selected = "Cluster 1"
else:
    selected = "Cluster 2"

# PQ: Simple vector compression
def pq(vector):
    return [round(x * 10) for x in vector]

# OPQ: Illustrative 90-degree rotation
def rotate(vector):
    return [-vector[1], vector[0]]

# Residual quantization
residual = [
    round(x - y, 2)
    for x, y in zip(products["Laptop"], center1)
]

nearest = min(
    clusters[selected],
    key=lambda p: distance(products[p], query)
)

print("Selected IVF Cluster:", selected)
print("PQ Code:", pq(products["Laptop"]))
print("OPQ Rotated Vector:", rotate(products["Laptop"]))
print("Residual Vector:", residual)
print("Nearest Product:", nearest)
print("--------------------------------")