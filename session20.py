import math

print("SESSION 20: DISTANCE METRICS")
print("--------------------------------")

query = [0.8, 0.6, 0.5]
product = [0.85, 0.6, 0.5]

# Euclidean Distance
euclidean = math.sqrt(sum(
    (a - b) ** 2 for a, b in zip(query, product)
))

# Manhattan Distance
manhattan = sum(
    abs(a - b) for a, b in zip(query, product)
)

# Dot Product
dot = sum(a * b for a, b in zip(query, product))

# Cosine Similarity
norm1 = math.sqrt(sum(a ** 2 for a in query))
norm2 = math.sqrt(sum(b ** 2 for b in product))
cosine = dot / (norm1 * norm2)

print("Euclidean Distance:", round(euclidean, 4))
print("Manhattan Distance:", round(manhattan, 4))
print("Dot Product:", round(dot, 4))
print("Cosine Similarity:", round(cosine, 4))
print("--------------------------------")