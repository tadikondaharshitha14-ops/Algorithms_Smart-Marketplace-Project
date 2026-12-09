
"""
Session 15: Count-Min Sketch for Query Frequency
Smart Marketplace Search and Real Time Analytics System
"""

import hashlib
import math


# --------------------------------------------------
# 1. COUNT-MIN SKETCH IMPLEMENTATION
# --------------------------------------------------

class CountMinSketch:

    def __init__(self, epsilon=0.1, delta=0.05):

        self.epsilon = epsilon
        self.delta = delta

        # Calculate width and depth
        self.width = math.ceil(math.e / epsilon)
        self.depth = math.ceil(math.log(1 / delta))

        # Initialize counters
        self.table = [
            [0] * self.width
            for _ in range(self.depth)
        ]

    def hash_index(self, item, row):

        value = str(row) + "|" + str(item)

        hashed = hashlib.sha256(
            value.encode()
        ).hexdigest()

        return int(hashed, 16) % self.width

    def add(self, item, count=1):

        for row in range(self.depth):

            index = self.hash_index(item, row)

            self.table[row][index] += count

    def estimate(self, item):

        counters = []

        for row in range(self.depth):

            index = self.hash_index(item, row)

            counters.append(self.table[row][index])

        return min(counters)


# --------------------------------------------------
# 2. MAIN PROGRAM
# --------------------------------------------------

def main():

    print("SESSION 15: COUNT-MIN SKETCH")
    print("=" * 45)

    # Create a skewed search query stream
    queries = []

    query_counts = {
        "laptop": 400,
        "mobile": 250,
        "shoes": 150,
        "headphones": 100,
        "watch": 60,
        "tablet": 30,
        "camera": 9,
        "wireless mouse": 1
    }

    for query, count in query_counts.items():
        queries.extend([query] * count)

    print("\n1. SEARCH QUERY DATA")
    print("-" * 45)

    print("Total search records:", len(queries))
    print("Different search queries:", len(query_counts))

    # EXACT FREQUENCY MAP
    print("\n2. EXACT FREQUENCY COUNTS")
    print("-" * 45)

    exact = {}

    for query in queries:
        exact[query] = exact.get(query, 0) + 1

    for query, count in exact.items():
        print(query, ":", count)

    # BASIC COUNT-MIN SKETCH
    print("\n3. COUNT-MIN SKETCH ESTIMATION")
    print("-" * 45)

    cms = CountMinSketch(
        epsilon=0.1,
        delta=0.05
    )

    for query in queries:
        cms.add(query)

    print("Epsilon:", cms.epsilon)
    print("Delta:", cms.delta)
    print("Width:", cms.width)
    print("Depth:", cms.depth)

    print("\nQuery | Exact | Estimated | Error")

    for query, exact_count in exact.items():

        estimate = cms.estimate(query)

        error = estimate - exact_count

        print(
            query, "|",
            exact_count, "|",
            estimate, "|",
            error
        )

    # WIDTH AND DEPTH COMPARISON
    print("\n4. WIDTH AND DEPTH COMPARISON")
    print("-" * 45)

    for epsilon, delta in [
        (0.2, 0.1),
        (0.1, 0.05),
        (0.05, 0.01)
    ]:

        test_cms = CountMinSketch(
            epsilon=epsilon,
            delta=delta
        )

        for query in queries:
            test_cms.add(query)

        print(
            "Epsilon:", epsilon,
            "| Delta:", delta,
            "| Width:", test_cms.width,
            "| Depth:", test_cms.depth,
            "| Laptop estimate:", test_cms.estimate("laptop"),
            "| Counters:", test_cms.width * test_cms.depth
        )

    # RARE QUERY COLLISION TEST
    print("\n5. RARE QUERY COLLISION TEST")
    print("-" * 45)

    collision_cms = CountMinSketch(
        epsilon=1,
        delta=0.5
    )

    # Width becomes small, so collisions are likely
    collision_cms.add("popular-query", 100)
    collision_cms.add("rare-query", 1)

    print("Exact popular-query count: 100")
    print("Exact rare-query count: 1")

    print(
        "Estimated rare-query count:",
        collision_cms.estimate("rare-query")
    )

    print(
        "Rare query overestimated:",
        collision_cms.estimate("rare-query") > 1
    )

    # MEMORY COMPARISON
    print("\n6. MEMORY COMPARISON")
    print("-" * 45)

    counter_count = cms.width * cms.depth

    print("CMS counters:", counter_count)
    print("Approximate counter memory:",
          counter_count * 4, "bytes (4 bytes per counter)")

    print("Exact map entries:", len(exact))

    print("\nSESSION 15 COMPLETED")
    print("=" * 45)


if __name__ == "__main__":
    main()
