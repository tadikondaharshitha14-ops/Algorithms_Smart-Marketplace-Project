
"""
Session 16: Latency Percentiles with t-digest
Smart Marketplace Search and Real Time Analytics System
"""

import math
import random
import bisect


# --------------------------------------------------
# 1. T-DIGEST IMPLEMENTATION
# --------------------------------------------------

class TDigest:

    def __init__(self, compression=100):

        self.compression = compression
        self.centroids = []
        self.count = 0

    def scale(self, q):

        q = min(1.0, max(0.0, q))

        return self.compression * (
            math.asin(2 * q - 1) + math.pi / 2
        ) / math.pi

    def add(self, value):

        self.centroids.append([float(value), 1])
        self.count += 1

        if len(self.centroids) > self.compression * 20:
            self.compress()

    def compress(self):

        if len(self.centroids) <= 1:
            return

        items = sorted(
            self.centroids,
            key=lambda c: c[0]
        )

        merged = []

        mean, weight = items[0]
        cumulative = 0

        for next_mean, next_weight in items[1:]:

            q0 = cumulative / self.count

            q1 = (
                cumulative + weight + next_weight
            ) / self.count

            if self.scale(q1) - self.scale(q0) <= 1:

                new_weight = weight + next_weight

                mean = (
                    mean * weight +
                    next_mean * next_weight
                ) / new_weight

                weight = new_weight

            else:

                merged.append([mean, weight])

                cumulative += weight

                mean, weight = next_mean, next_weight

        merged.append([mean, weight])

        self.centroids = merged

    def quantile(self, q):

        self.compress()

        if not self.centroids:
            return 0

        if q <= 0:
            return self.centroids[0][0]

        if q >= 1:
            return self.centroids[-1][0]

        target = q * (self.count - 1)
        cumulative = 0

        for mean, weight in self.centroids:

            if target < cumulative + weight:
                return mean

            cumulative += weight

        return self.centroids[-1][0]


# --------------------------------------------------
# 2. EXACT PERCENTILE CALCULATION
# --------------------------------------------------

def exact_quantile(values, q):

    sorted_values = sorted(values)

    position = q * (len(sorted_values) - 1)

    lower = int(position)
    upper = min(lower + 1, len(sorted_values) - 1)

    fraction = position - lower

    return (
        sorted_values[lower] +
        (sorted_values[upper] - sorted_values[lower])
        * fraction
    )


# --------------------------------------------------
# 3. MAIN PROGRAM
# --------------------------------------------------

def main():

    print("SESSION 16: T-DIGEST LATENCY PERCENTILES")
    print("=" * 50)

    # Generate reproducible marketplace response times
    rng = random.Random(42)

    latencies = [
        max(
            1,
            rng.lognormvariate(math.log(80), 0.55)
        )
        for _ in range(10000)
    ]

    # Add slow response-time examples
    latencies.extend([
        500, 650, 800, 1000, 1500,
        2000, 3000, 5000, 8000, 10000
    ])

    print("\n1. LATENCY DATA")
    print("-" * 50)

    print("Total latency records:", len(latencies))
    print("Minimum latency:", round(min(latencies), 2), "ms")
    print("Maximum latency:", round(max(latencies), 2), "ms")

    # Calculate exact percentiles
    percentiles = [0.50, 0.95, 0.99]

    print("\n2. EXACT PERCENTILES")
    print("-" * 50)

    exact_results = {}

    for q in percentiles:

        result = exact_quantile(latencies, q)

        exact_results[q] = result

        print(
            "P", int(q * 100), ":",
            round(result, 2), "ms"
        )

    # T-DIGEST ESTIMATION
    print("\n3. T-DIGEST ESTIMATION")
    print("-" * 50)

    digest = TDigest(compression=100)

    for value in latencies:
        digest.add(value)
    digest.compress()
    print("Compression:", digest.compression)
    print("Total records:", digest.count)
    print("Centroids:", len(digest.centroids))

    print("\nPercentile | Exact | Estimated | Value Error")

    for q in percentiles:

        exact = exact_results[q]
        estimated = digest.quantile(q)

        error = abs(estimated - exact)

        print(
            "P", int(q * 100), "|",
            round(exact, 2), "|",
            round(estimated, 2), "|",
            round(error, 2)
        )

    # COMPRESSION COMPARISON
    print("\n4. COMPRESSION COMPARISON")
    print("-" * 50)

    sorted_latencies = sorted(latencies)

    print(
        "Compression | Centroids | P50 Error | "
        "P95 Error | P99 Error"
    )

    for compression in [20, 50, 100, 200]:

        test_digest = TDigest(
            compression=compression
        )

        for value in latencies:
            test_digest.add(value)

        test_digest.compress()

        errors = []

        for q in percentiles:

            estimated = test_digest.quantile(q)

            exact = exact_results[q]

            errors.append(abs(estimated - exact))

        print(
            compression, "|",
            len(test_digest.centroids), "|",
            round(errors[0], 2), "|",
            round(errors[1], 2), "|",
            round(errors[2], 2)
        )

    # RANK ERROR
    print("\n5. RANK ERROR")
    print("-" * 50)

    for q in percentiles:

        estimated = digest.quantile(q)

        estimated_rank = (
            bisect.bisect_left(
                sorted_latencies,
                estimated
            ) / len(sorted_latencies)
        )

        rank_error = abs(estimated_rank - q) * 100

        print(
            "P", int(q * 100),
            "Rank error:",
            round(rank_error, 3),
            "percentage points"
        )

    # MEMORY COMPARISON
    print("\n6. MEMORY COMPARISON")
    print("-" * 50)

    centroid_count = len(digest.centroids)

    print("Original latency records:", len(latencies))
    print("Stored centroids:", centroid_count)

    print(
        "Approximate centroid payload:",
        centroid_count * 16,
        "bytes"
    )

    print(
        "(Assumes 16 bytes per centroid; "
        "excludes Python object overhead)"
    )

    print("\nSESSION 16 COMPLETED")
    print("=" * 50)


if __name__ == "__main__":
    main()
