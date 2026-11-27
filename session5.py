
import csv
import time

# Read product data
with open("data/products.csv", "r") as file:
    products = list(csv.DictReader(file))

# Baseline: Linear Search
def linear_search(product_id):
    for product in products:
        if product["id"] == str(product_id):
            return product
    return None

# Optimised: Dictionary Search
product_index = {}

for product in products:
    product_index[product["id"]] = product

def dictionary_search(product_id):
    return product_index.get(str(product_id))

# Perform repeated searches
search_id = "10"
number_of_searches = 10000

# Measure linear search time
start = time.perf_counter()

for i in range(number_of_searches):
    result1 = linear_search(search_id)

linear_time = time.perf_counter() - start

# Measure dictionary search time
start = time.perf_counter()

for i in range(number_of_searches):
    result2 = dictionary_search(search_id)

dictionary_time = time.perf_counter() - start

# Display results
print("SESSION 5: PROFILING-DRIVEN OPTIMISATION")
print("Total products:", len(products))
print("Number of searches:", number_of_searches)

print("\nLinear Search Time:", linear_time)
print("Dictionary Search Time:", dictionary_time)

print("\nLinear Search Correct:", result1 == result2)
print("Dictionary Search Correct:", result2 is not None)

if dictionary_time < linear_time:
    print("\nOptimised method: Dictionary Search")
else:
    print("\nOptimised method: No improvement observed")
