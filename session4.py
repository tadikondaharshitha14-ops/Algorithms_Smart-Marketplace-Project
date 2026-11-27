
import csv
import hashlib

# Read products
with open("data/products.csv", "r") as file:
    products = list(csv.DictReader(file))


# Generate a small fingerprint
def fingerprint(text):
    hash_value = hashlib.md5(text.encode()).hexdigest()
    return hash_value[:2]


# Group products using fingerprints
groups = {}

for product in products:
    description = product["description"]
    key = fingerprint(description)

    if key not in groups:
        groups[key] = []

    groups[key].append(product)


# Verify original descriptions
duplicates = []

for group in groups.values():

    if len(group) > 1:

        for i in range(len(group)):
            for j in range(i + 1, len(group)):

                if group[i]["description"] == group[j]["description"]:
                    duplicates.append(
                        (group[i]["id"], group[j]["id"])
                    )


print("Total products:", len(products))
print("Fingerprint groups:", len(groups))
print("Confirmed duplicate pairs:", duplicates)
print("Duplicate detection completed!")
