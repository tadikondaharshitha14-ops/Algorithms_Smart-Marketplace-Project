
import csv
import math

# Read the original 20 products
with open("data/products.csv", "r") as file:
    products = list(csv.DictReader(file))

# Manually verified matching IDs in the original 20 products
correct_ids = [1, 2, 3, 8, 11, 13, 14, 18]

# Assume one block contains 4 products
BLOCK_SIZE = 4

# Test three catalogue sizes
for size in [20, 100, 500]:

    # Create a larger catalogue using the original records
    count = size // 20
    catalogue = []

    for copy in range(count):
        for product in products:
            new_product = product.copy()
            new_product["id"] = copy * 20 + int(product["id"])
            catalogue.append(new_product)

    # Perform linear search
    found_ids = []
    operations = 0

    for product in catalogue:
        operations += 1

        if (product["category"] == "Laptop"
                and int(product["price"]) <= 60000
                and int(product["stock"]) > 0):
            found_ids.append(int(product["id"]))

    # Build expected IDs from manually checked original results
    expected_ids = []

    for copy in range(count):
        for product_id in correct_ids:
            expected_ids.append(copy * 20 + product_id)

    # Simulate sequential block reads
    block_reads = math.ceil(size / BLOCK_SIZE)

    print("\nCatalogue size:", size)
    print("Matching products:", len(found_ids))
    print("Operations:", operations)
    print("Simulated block reads:", block_reads)
    print("Correct result:", found_ids == expected_ids)
