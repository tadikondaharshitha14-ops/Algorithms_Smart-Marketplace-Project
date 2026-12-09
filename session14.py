
"""
Session 14: HyperLogLog - Counting Unique Visitors
Smart Marketplace Search and Real Time Analytics System
"""

import hashlib
import math


# --------------------------------------------------
# 1. HYPERLOGLOG IMPLEMENTATION
# --------------------------------------------------

class HyperLogLog:

    def __init__(self, precision=8, seed=0):

        self.precision = precision
        self.seed = seed
        self.register_count = 1 << precision
        self.registers = bytearray(self.register_count)

    def add(self, item):

        # Generate a reproducible 64-bit hash
        value = str(self.seed) + "|" + str(item)

        hashed = hashlib.sha256(
            value.encode()
        ).digest()[:8]

        number = int.from_bytes(hashed, "big")

        # Select register using first precision bits
        index = number >> (64 - self.precision)

        # Remaining bits are used to calculate rank
        remaining = number & (
            (1 << (64 - self.precision)) - 1
        )

        width = 64 - self.precision

        if remaining == 0:
            rank = width + 1
        else:
            rank = width - remaining.bit_length() + 1

        # Store maximum rank in the register
        self.registers[index] = max(
            self.registers[index], rank
        )

    def estimate(self):

        m = self.register_count

        if m == 16:
            alpha = 0.673
        elif m == 32:
            alpha = 0.697
        elif m == 64:
            alpha = 0.709
        else:
            alpha = 0.7213 / (1 + 1.079 / m)

        total = sum(
            2.0 ** (-register)
            for register in self.registers
        )

        raw_estimate = alpha * m * m / total

        # Small-cardinality correction
        zero_registers = self.registers.count(0)

        if raw_estimate <= 2.5 * m and zero_registers > 0:

            return m * math.log(m / zero_registers)

        return raw_estimate

    def merge(self, other):

        if (
            self.precision != other.precision
            or self.seed != other.seed
        ):
            raise ValueError(
                "HyperLogLog configurations must match"
            )

        for i in range(self.register_count):

            self.registers[i] = max(
                self.registers[i],
                other.registers[i]
            )


# --------------------------------------------------
# 2. MAIN PROGRAM
# --------------------------------------------------

def main():

    print("SESSION 14: HYPERLOGLOG")
    print("=" * 45)

    # Create visitor data with repeated IDs
    visitors = []

    for i in range(1, 5001):
        visitors.append("visitor-" + str(i))

    # Add repeated visitors
    visitors.extend(visitors[:2000])
    visitors.extend(visitors[1000:3000])

    exact_count = len(set(visitors))

    print("\n1. VISITOR DATA")
    print("-" * 45)

    print("Total visitor records:", len(visitors))
    print("Exact unique visitors:", exact_count)

    # BASIC HYPERLOGLOG
    print("\n2. HYPERLOGLOG ESTIMATION")
    print("-" * 45)

    hll = HyperLogLog(precision=8, seed=0)

    for visitor in visitors:
        hll.add(visitor)

    estimate = hll.estimate()

    error = abs(estimate - exact_count) / exact_count * 100

    print("Register count:", hll.register_count)
    print("Estimated unique visitors:", round(estimate))
    print("Exact unique visitors:", exact_count)
    print("Relative error:", round(error, 2), "%")

    print("Register memory:",
          hll.register_count, "bytes (1 byte per register)")

    # REPEATED VISITOR TEST
    print("\n3. REPEATED VISITOR TEST")
    print("-" * 45)

    repeated_hll = HyperLogLog(precision=8)

    repeated_hll.add("visitor-A")
    repeated_hll.add("visitor-B")
    repeated_hll.add("visitor-A")
    repeated_hll.add("visitor-C")
    repeated_hll.add("visitor-B")

    print("Total records: 5")
    print("Exact unique visitors:", 3)
    print("HyperLogLog estimate:",
          round(repeated_hll.estimate()))

    # DIFFERENT REGISTER COUNTS
    print("\n4. REGISTER COUNT COMPARISON")
    print("-" * 45)

    for precision in [4, 6, 8]:

        test_hll = HyperLogLog(precision=precision)

        for visitor in visitors:
            test_hll.add(visitor)

        result = test_hll.estimate()

        print(
            "Registers:", test_hll.register_count,
            "| Estimate:", round(result),
            "| Memory:", test_hll.register_count, "bytes"
        )

    # DIFFERENT SEEDS
    print("\n5. RESULTS OVER FIVE SEEDS")
    print("-" * 45)

    print("Seed | Estimate | Relative Error")

    for seed in range(5):

        test_hll = HyperLogLog(
            precision=8,
            seed=seed
        )

        for visitor in visitors:
            test_hll.add(visitor)

        result = test_hll.estimate()

        seed_error = (
            abs(result - exact_count) / exact_count * 100
        )

        print(
            seed, "|",
            round(result), "|",
            round(seed_error, 2), "%"
        )

    # SMALL CARDINALITY TEST
    print("\n6. SMALL CARDINALITY TEST")
    print("-" * 45)

    small_hll = HyperLogLog(precision=6)

    small_visitors = ["user-A", "user-B", "user-C"]

    for visitor in small_visitors:
        small_hll.add(visitor)

    print("Exact unique visitors:", len(set(small_visitors)))
    print("Estimated unique visitors:",
          round(small_hll.estimate()))

    # MERGE TEST
    print("\n7. HYPERLOGLOG MERGE TEST")
    print("-" * 45)

    first_half = HyperLogLog(precision=8, seed=0)
    second_half = HyperLogLog(precision=8, seed=0)

    for visitor in visitors[:len(visitors) // 2]:
        first_half.add(visitor)

    for visitor in visitors[len(visitors) // 2:]:
        second_half.add(visitor)

    first_half.merge(second_half)

    print("Merged estimate:", round(first_half.estimate()))
    print("Exact unique visitors:", exact_count)
    print("Merge successful: True")

    print("\nSESSION 14 COMPLETED")
    print("=" * 45)


if __name__ == "__main__":
    main()
