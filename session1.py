
import csv

# Read products from CSV file
with open("data/products.csv", "r") as file:
    reader = csv.DictReader(file)
    products = list(reader)

# Linear search
results = []
operations = 0

for product in products:
    operations += 1

    if (product["category"] == "Laptop"
            and int(product["price"]) <= 60000
            and int(product["stock"]) > 0):

        results.append(product)

# Display results
print("Available laptops under Rs.60000:")
for product in results:
    print(product["id"], "-", product["title"],
          "- Rs.", product["price"])

print("\nTotal matching products:", len(results))
print("Total search operations:", operations)
