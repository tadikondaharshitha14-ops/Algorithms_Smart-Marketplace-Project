
import pandas as pd
import math

# ==========================================
# SESSION 19: EXACT VECTOR SEARCH
# ==========================================

# Load product dataset
products = pd.read_csv("data/products.csv")

# Fixed demonstration vectors
product_vectors = {
    1: [0.9, 0.8, 0.1],
    2: [0.85, 0.75, 0.2],
    3: [0.95, 0.9, 0.1],
    4: [0.1, 0.2, 0.9],
    5: [0.1, 0.3, 0.95],
    6: [0.2, 0.1, 0.2],
    7: [0.2, 0.2, 0.1],
    8: [0.9, 0.95, 0.2],
    9: [0.2, 0.4, 0.8],
    10: [0.3, 0.2, 0.2],
    11: [0.8, 0.7, 0.2],
    12: [0.2, 0.1, 0.3],
    13: [0.95, 0.9, 0.2],
    14: [0.9, 0.8, 0.3],
    15: [0.1, 0.2, 0.7],
    16: [0.3, 0.2, 0.8],
    17: [0.2, 0.1, 0.2],
    18: [0.85, 0.8, 0.2],
    19: [0.2, 0.1, 0.4],
    20: [0.2, 0.2, 0.3]
}

# Query vector: portable computer
query_vector = [0.9, 0.8, 0.15]


# Euclidean distance
def euclidean_distance(v1, v2):
    return math.sqrt(
        sum((a - b) ** 2 for a, b in zip(v1, v2))
    )


# Exhaustive exact search
results = []

for _, product in products.iterrows():

    product_id = int(product["id"])

    distance = euclidean_distance(
        query_vector,
        product_vectors[product_id]
    )

    results.append({
        "Product": product["title"],
        "Category": product["category"],
        "Distance": distance
    })


# Sort by nearest distance
results.sort(key=lambda x: x["Distance"])

# Display top 5
print("SESSION 19: EXACT VECTOR SEARCH")
print("--------------------------------")

for item in results[:5]:
    print(
        item["Product"],
        "| Distance:",
        round(item["Distance"], 4)
    )

print("--------------------------------")
print("Total products searched:", len(products))
print("Search method: Exhaustive Exact Search")
print("Vector dimensions:", len(query_vector))
print("Top 5 neighbours displayed.")
