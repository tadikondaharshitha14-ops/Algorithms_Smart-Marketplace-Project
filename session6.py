import csv
import time

# Read original products
with open("data/products.csv", "r") as file:
    original_products = list(csv.DictReader(file))

sizes = [20, 100, 500, 1000]

print("SESSION 6: CHOOSING THE RIGHT COMPUTATIONAL MODEL")

for size in sizes:

    # Generate products with unique IDs
    products = []

    for i in range(size):
        product = original_products[i % 20].copy()
        product["id"] = str(i + 1)
        products.append(product)

    # Select the last five product IDs
    requests = [str(i) for i in range(size - 4, size + 1)]

    # Linear Search
    linear_operations = 0
    start = time.perf_counter()

    linear_results = []

    for product_id in requests:
        result = None

        for product in products:
            linear_operations += 1

            if product["id"] == product_id:
                result = product
                break

        linear_results.append(result)

    linear_time = time.perf_counter() - start

    # Dictionary Search
    start = time.perf_counter()

    product_index = {p["id"]: p for p in products}

    dictionary_results = [
        product_index.get(product_id) for product_id in requests
    ]

    dictionary_time = time.perf_counter() - start

    # Batched Search: one pass through the catalogue
    start = time.perf_counter()

    request_set = set(requests)
    batch_results = {}

    for product in products:
        if product["id"] in request_set:
            batch_results[product["id"]] = product

    batch_results_list = [
        batch_results.get(product_id) for product_id in requests
    ]

    batch_time = time.perf_counter() - start

    # Simulated block reads
    block_size = 4
    block_reads = (size + block_size - 1) // block_size

    print("\nCatalogue Size:", size)
    print("Number of Requests:", len(requests))
    print("Linear Search Operations:", linear_operations)
    print("Batched Search Operations:", size)
    print("Simulated Block Reads:", block_reads)

    print("Linear Search Time:", round(linear_time, 8))
    print("Dictionary Search Time:", round(dictionary_time, 8))
    print("Batched Search Time:", round(batch_time, 8))

    print("Linear Correct:", linear_results == dictionary_results)
    print("Batched Correct:", batch_results_list == dictionary_results)