import math

print("SESSION 22: HNSW, NSG AND DiskANN")
print("--------------------------------")

points = {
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

# Simplified graph search demonstration
def graph_search(graph, start):
    current = start

    while True:
        neighbours = graph[current] + [current]
        best = min(
            neighbours,
            key=lambda p: distance(points[p], query)
        )

        if best == current:
            return current

        current = best

# HNSW simplified graph
hnsw = {
    "Watch": ["Mobile"],
    "Mobile": ["Tablet", "Laptop"],
    "Tablet": ["Laptop"],
    "Laptop": []
}

# NSG simplified graph
nsg = {
    "Watch": ["Mobile", "Tablet"],
    "Mobile": ["Tablet"],
    "Tablet": ["Laptop"],
    "Laptop": []
}

# DiskANN simplified graph
diskann = {
    "Watch": ["Mobile"],
    "Mobile": ["Laptop", "Tablet"],
    "Tablet": ["Laptop"],
    "Laptop": []
}

print("HNSW Result:", graph_search(hnsw, "Watch"))
print("NSG Result:", graph_search(nsg, "Watch"))
print("DiskANN Result:", graph_search(diskann, "Watch"))

print("--------------------------------")