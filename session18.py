
"""
Session 18: Heavy Hitters and Approximation Review
Smart Marketplace Search and Real Time Analytics System
"""

from collections import Counter
import random


# --------------------------------------------------
# 1. GENERATE A SKEWED PRODUCT EVENT STREAM
# --------------------------------------------------

def generate_stream():

    frequencies = {
        "Laptop": 3000,
        "Mobile": 2200,
        "Headphones": 1500,
        "Shoes": 1000,
        "Watch": 800,
        "Tablet": 600,
        "Camera": 400,
        "Keyboard": 250,
        "Mouse": 150,
        "Charger": 100
    }

    stream = []

    for product, count in frequencies.items():
        stream.extend([product] * count)

    random.Random(42).shuffle(stream)

    return stream


# --------------------------------------------------
# 2. EXACT FREQUENCY COUNTING
# --------------------------------------------------

def exact_count(stream):

    return Counter(stream)


# --------------------------------------------------
# 3. MISRA-GRIES ALGORITHM
# --------------------------------------------------

def misra_gries(stream, capacity):

    counters = {}

    decrement_operations = 0

    for item in stream:

        if item in counters:

            counters[item] += 1

        elif len(counters) < capacity:

            counters[item] = 1

        else:

            decrement_operations += 1

            items_to_remove = []

            for key in counters:

                counters[key] -= 1

                if counters[key] == 0:
                    items_to_remove.append(key)

            for key in items_to_remove:
                del counters[key]

    return counters, decrement_operations


# --------------------------------------------------
# 4. SPACE-SAVING ALGORITHM
# --------------------------------------------------

def space_saving(stream, capacity):

    counters = {}

    replacement_operations = 0

    for item in stream:

        if item in counters:

            counters[item] += 1

        elif len(counters) < capacity:

            counters[item] = 1

        else:

            replacement_operations += 1

            minimum_item = min(
                counters,
                key=lambda key: (counters[key], key)
            )

            minimum_count = counters[minimum_item]

            del counters[minimum_item]

            counters[item] = minimum_count + 1

    return counters, replacement_operations


# --------------------------------------------------
# 5. SMALL COUNTER TRACE
# --------------------------------------------------

def show_counter_trace():

    print("\n1. COUNTER OPERATION TRACE")
    print("-" * 65)

    sample = ["A", "B", "C", "D", "A", "B", "E", "A"]

    print("Sample stream:", sample)
    print("Counter capacity: 3")

    mg, mg_decrements = misra_gries(sample, 3)

    ss, ss_replacements = space_saving(sample, 3)

    print("\nMisra-Gries counters:", mg)
    print("Misra-Gries decrement operations:", mg_decrements)

    print("\nSpace-Saving counters:", ss)
    print("Space-Saving replacement operations:", ss_replacements)


# --------------------------------------------------
# 6. COMPARE APPROXIMATE RESULTS WITH EXACT RESULTS
# --------------------------------------------------

def show_comparison(name, candidates, exact, top_products):

    print("\n" + name)
    print("-" * 80)

    print(
        "{:<15} {:>12} {:>12} {:>12} {:>12}".format(
            "Product",
            "Exact",
            "Estimate",
            "Abs Error",
            "Exact Rank"
        )
    )

    for product in sorted(candidates):

        estimate = candidates[product]
        actual = exact[product]
        error = abs(actual - estimate)
        rank = top_products.index(product) + 1

        print(
            "{:<15} {:>12} {:>12} {:>12} {:>12}".format(
                product,
                actual,
                estimate,
                error,
                rank
            )
        )


# --------------------------------------------------
# 7. MAIN PROGRAM
# --------------------------------------------------

def main():

    print("SESSION 18: HEAVY HITTERS AND APPROXIMATION REVIEW")
    print("=" * 80)

    # Counter operation demonstration
    show_counter_trace()

    # Generate main stream
    stream = generate_stream()

    total_events = len(stream)

    exact = exact_count(stream)

    top_products = [
        product
        for product, count in exact.most_common()
    ]

    print("\n\n2. MARKETPLACE EVENT DATA")
    print("-" * 80)

    print("Total product events:", total_events)
    print("Different products:", len(exact))

    print("\nExact product frequencies:")

    for product, count in exact.most_common():

        print(product, ":", count)

    # Exact top five
    print("\n\n3. EXACT TOP 5 PRODUCTS")
    print("-" * 80)

    for rank, (product, count) in enumerate(
        exact.most_common(5), start=1
    ):

        print(
            "Rank", rank,
            ":", product,
            "Frequency:", count
        )

    # Run Misra-Gries
    capacity = 5

    mg_candidates, mg_decrements = misra_gries(
        stream, capacity
    )

    # Run Space-Saving
    ss_candidates, ss_replacements = space_saving(
        stream, capacity
    )

    print("\n\n4. MISRA-GRIES RESULTS")
    print("-" * 80)

    print("Counter capacity:", capacity)
    print("Retained candidates:", len(mg_candidates))
    print("Decrement operations:", mg_decrements)

    show_comparison(
        "MISRA-GRIES: EXACT VS APPROXIMATE",
        mg_candidates,
        exact,
        top_products
    )

    print("\n\n5. SPACE-SAVING RESULTS")
    print("-" * 80)

    print("Counter capacity:", capacity)
    print("Retained candidates:", len(ss_candidates))
    print("Replacement operations:", ss_replacements)

    show_comparison(
        "SPACE-SAVING: EXACT VS APPROXIMATE",
        ss_candidates,
        exact,
        top_products
    )

    # Candidate recall
    exact_top5 = set(top_products[:5])

    mg_recall = (
        len(exact_top5 & set(mg_candidates))
        / len(exact_top5)
    )

    ss_recall = (
        len(exact_top5 & set(ss_candidates))
        / len(exact_top5)
    )

    print("\n\n6. TOP-5 CANDIDATE COMPARISON")
    print("-" * 80)

    print("Exact top-5:", sorted(exact_top5))
    print("Misra-Gries candidates:", sorted(mg_candidates))
    print("Space-Saving candidates:", sorted(ss_candidates))

    print("Misra-Gries top-5 recall:", round(mg_recall, 2))
    print("Space-Saving top-5 recall:", round(ss_recall, 2))

    # Memory comparison
    print("\n\n7. MEMORY COMPARISON")
    print("-" * 80)

    print("Total events:", total_events)
    print("Exact frequency entries:", len(exact))
    print("Misra-Gries counters:", len(mg_candidates))
    print("Space-Saving counters:", len(ss_candidates))

    print(
        "Exact map approximate payload:",
        len(exact) * 16,
        "bytes"
    )

    print(
        "Misra-Gries approximate counter payload:",
        capacity * 16,
        "bytes"
    )

    print(
        "Space-Saving approximate counter payload:",
        capacity * 16,
        "bytes"
    )

    print("(Assumes 16 bytes per entry; excludes Python object overhead)")

    # Guarantee explanation
    print("\n\n8. ALGORITHM GUARANTEES")
    print("-" * 80)

    print("Misra-Gries:")
    print("- Uses at most", capacity, "counters.")
    print("- Any item with frequency greater than N/(k+1) is retained.")
    print("- Counter values do not exceed actual frequencies.")

    print("\nSpace-Saving:")
    print("- Uses at most", capacity, "counters.")
    print("- Any item with frequency greater than N/k is retained.")
    print("- Estimated counts are upper bounds for retained items.")
    print("- Ordering among candidates may differ from exact ranking.")

    print("\nCount-Min Sketch comparison:")
    print("- Estimates the count of a specified item.")
    print("- Does not directly enumerate all heavy hitters.")

    print("\nGuarantee type:")
    print("- Misra-Gries threshold guarantee: deterministic.")
    print("- Space-Saving threshold guarantee: deterministic.")
    print("- Observed recall and ordering: empirical for this dataset.")

    print("\nSESSION 18 COMPLETED")
    print("=" * 80)


if __name__ == "__main__":
    main()
