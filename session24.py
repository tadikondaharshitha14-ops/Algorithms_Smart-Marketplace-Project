import math
import time

print("SESSION 24: INTEGRATED VECTOR SEARCH")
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

start = time.perf_counter()

# Exact search
exact = min(
    products,
    key=lambda p: distance(products[p], query)
)

# Filter electronic products
filtered = {
    p: v for p, v in products.items()
    if p in ["Laptop", "Mobile", "Tablet"]
}

# Approximate search using a selected cluster
cluster = ["Laptop", "Tablet"]

approx = min(
    cluster,
    key=lambda p: distance(products[p], query)
)

elapsed = (time.perf_counter() - start) * 1000

accuracy = 100 if exact == approx else 0

print("Exact Search Result:", exact)
print("Filtered Products:", list(filtered))
print("Approximate Search Result:", approx)
print("Accuracy:", accuracy, "%")
print("Execution Time:", round(elapsed, 4), "ms")
print("--------------------------------")