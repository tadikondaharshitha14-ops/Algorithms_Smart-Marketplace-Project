
"""
Session 13: Bloom Filters and Variants
Smart Marketplace Search and Real Time Analytics System
"""

import csv
import math
import hashlib


# --------------------------------------------------
# 1. BASIC BLOOM FILTER
# --------------------------------------------------

class BloomFilter:

    def __init__(self, expected_items, false_positive_rate=0.05):

        self.size = math.ceil(
            -expected_items * math.log(false_positive_rate)
            / (math.log(2) ** 2)
        )

        self.hash_count = max(
            1, round((self.size / expected_items) * math.log(2))
        )

        self.bits = [False] * self.size

    def get_positions(self, item):

        item = str(item)

        h1 = int(hashlib.sha256(
            (item + "|first").encode()
        ).hexdigest(), 16)

        h2 = int(hashlib.sha256(
            (item + "|second").encode()
        ).hexdigest(), 16)

        h2 = h2 or 1

        return [
            (h1 + i * h2) % self.size
            for i in range(self.hash_count)
        ]

    def add(self, item):

        for position in self.get_positions(item):
            self.bits[position] = True

    def might_contain(self, item):

        for position in self.get_positions(item):
            if not self.bits[position]:
                return False

        return True


# --------------------------------------------------
# 2. LOAD PRODUCTS
# --------------------------------------------------

def load_products():

    products = {}

    with open(
        "data/products.csv",
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:
            products[row["id"]] = row

    return products


# --------------------------------------------------
# 3. SCALABLE BLOOM FILTER
# --------------------------------------------------

class ScalableBloomFilter:

    def __init__(self, initial_capacity=5):

        self.capacity = initial_capacity
        self.filters = [BloomFilter(initial_capacity, 0.05)]
        self.count = 0

    def add(self, item):

        current_filter = self.filters[-1]

        if self.count >= self.capacity:

            self.capacity *= 2

            self.filters.append(
                BloomFilter(self.capacity, 0.05)
            )

            print("New Bloom Filter layer created!")

            self.count = 0

        self.filters[-1].add(item)
        self.count += 1

    def might_contain(self, item):

        return any(
            bloom.might_contain(item)
            for bloom in self.filters
        )


# --------------------------------------------------
# 4. COUNTING BLOOM FILTER
# --------------------------------------------------

class CountingBloomFilter:

    def __init__(self, size=50, hash_count=3):

        self.size = size
        self.hash_count = hash_count
        self.counters = [0] * size

    def get_positions(self, item):

        positions = []

        for i in range(self.hash_count):

            value = hashlib.sha256(
                (str(item) + str(i)).encode()
            ).hexdigest()

            positions.append(int(value, 16) % self.size)

        return positions

    def add(self, item):

        for position in self.get_positions(item):
            self.counters[position] += 1

    def remove(self, item):

        positions = self.get_positions(item)

        if not all(self.counters[p] > 0 for p in positions):
            return False

        for position in positions:
            self.counters[position] -= 1

        return True

    def might_contain(self, item):

        return all(
            self.counters[p] > 0
            for p in self.get_positions(item)
        )


# --------------------------------------------------
# 5. CUCKOO FILTER GUIDED TRACE
# --------------------------------------------------

class CuckooFilterTrace:

    def __init__(self):

        self.buckets = [None, None, None]
        self.alternate_positions = {}

    def insert(self, fingerprint, primary, alternate):

        self.alternate_positions[fingerprint] = alternate

        if self.buckets[primary] is None:

            self.buckets[primary] = fingerprint
            print(f"Inserted {fingerprint} into bucket {primary}")
            return True

        displaced = self.buckets[primary]

        self.buckets[primary] = fingerprint

        print(f"Bucket {primary} is full.")
        print(f"Relocating {displaced} to bucket "
              f"{self.alternate_positions[displaced]}")

        target = self.alternate_positions[displaced]

        if self.buckets[target] is None:

            self.buckets[target] = displaced
            return True

        print("Relocation failed: target bucket is also full.")
        self.buckets[primary] = displaced
        return False

    def delete(self, fingerprint):

        for index in range(len(self.buckets)):

            if self.buckets[index] == fingerprint:

                self.buckets[index] = None
                print(f"Deleted {fingerprint} from bucket {index}")
                return True

        return False


# --------------------------------------------------
# 6. MAIN PROGRAM
# --------------------------------------------------

def main():

    print("SESSION 13: BLOOM FILTER")
    print("=" * 45)

    products = load_products()

    # BASIC BLOOM FILTER
    print("\n1. BASIC BLOOM FILTER")
    print("-" * 45)

    bloom = BloomFilter(len(products), 0.05)

    for product_id in products:
        bloom.add(product_id)

    print("Total products:", len(products))
    print("Bloom Filter bits:", bloom.size)
    print("Hash functions:", bloom.hash_count)
    print("Theoretical packed memory:",
          math.ceil(bloom.size / 8), "bytes")

    # SEARCH TESTS
    print("\n2. PRODUCT SEARCH")
    print("-" * 45)

    test_ids = ["1", "5", "10", "25", "100"]

    for product_id in test_ids:

        if bloom.might_contain(product_id):

            print("Product ID", product_id, ": Might Exist")

            if product_id in products:
                print("  Exact lookup: Product Found -",
                      products[product_id]["title"])
            else:
                print("  Exact lookup: Not Found (False Positive)")

        else:
            print("Product ID", product_id,
                  ": Definitely Not Exist")

    # FALSE POSITIVE MEASUREMENT
    print("\n3. FALSE POSITIVE MEASUREMENT")
    print("-" * 45)

    absent_ids = [
        "missing-" + str(i)
        for i in range(1000)
    ]

    false_positives = sum(
        1 for item in absent_ids
        if bloom.might_contain(item)
    )

    observed_rate = false_positives / len(absent_ids)

    print("Absent IDs tested:", len(absent_ids))
    print("False positives:", false_positives)
    print("Observed false-positive rate:",
          round(observed_rate * 100, 2), "%")
    print("Configured target rate: 5.00%")

    # NO FALSE NEGATIVES
    print("\n4. FALSE NEGATIVE CHECK")
    print("-" * 45)

    no_false_negatives = all(
        bloom.might_contain(item)
        for item in products
    )

    print("All inserted IDs detected:", no_false_negatives)

    # SCALABLE BLOOM FILTER
    print("\n5. SCALABLE BLOOM FILTER")
    print("-" * 45)

    scalable = ScalableBloomFilter(initial_capacity=5)

    for product_id in products:
        scalable.add(product_id)

    print("Total layers created:", len(scalable.filters))
    print("Product ID 1 detected:", scalable.might_contain("1"))

    # COUNTING BLOOM FILTER
    print("\n6. COUNTING BLOOM FILTER")
    print("-" * 45)

    counting = CountingBloomFilter()

    counting.add("101")
    counting.add("102")

    print("Before deletion, ID 101:",
          counting.might_contain("101"))

    counting.remove("101")

    print("After deletion, ID 101:",
          counting.might_contain("101"))

    print("ID 102 still detected:",
          counting.might_contain("102"))

    # CUCKOO FILTER TRACE
    print("\n7. CUCKOO FILTER TRACE")
    print("-" * 45)

    cuckoo = CuckooFilterTrace()

    cuckoo.insert("A", 0, 1)
    cuckoo.insert("B", 0, 2)

    print("Buckets after relocation:", cuckoo.buckets)

    cuckoo.delete("A")

    print("Buckets after deletion:", cuckoo.buckets)

    print("\nSESSION 13 COMPLETED")
    print("=" * 45)


if __name__ == "__main__":
    main()
