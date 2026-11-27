
import time
import csv

# Read original products
with open("data/products.csv", "r") as file:
    original = list(csv.DictReader(file))

# Create 50,000 products
products = original * 2500

indexes = list(range(len(products)))

# Repeat the experiment
for trial in range(1, 6):

    start = time.perf_counter()

    total1 = 0
    for product in products:
        total1 += int(product["price"])

    sequential_time = time.perf_counter() - start

    start = time.perf_counter()

    total2 = 0
    for index in indexes:
        total2 += int(products[index]["price"])

    indirect_time = time.perf_counter() - start

    print("\nTrial:", trial)
    print("Sequential time:", sequential_time)
    print("Indirect time:", indirect_time)
    print("Results correct:", total1 == total2)

print("\nTotal products:", len(products))
