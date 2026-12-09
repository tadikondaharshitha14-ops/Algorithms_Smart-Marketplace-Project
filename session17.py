
"""
Session 17: MinHash, LSH and SimHash
Smart Marketplace Search and Real Time Analytics System
"""

import hashlib
import itertools
import re


# --------------------------------------------------
# 1. PRODUCT DATA
# --------------------------------------------------

products = {
    1: "Dell Inspiron 15 laptop Intel Core i5 8GB RAM 512GB SSD",
    2: "Dell Inspiron 15 Laptop Intel Core i5 8GB RAM 512GB SSD",
    3: "Dell Inspiron 15 laptop Intel Core i5 16GB RAM 512GB SSD",
    4: "HP Pavilion laptop Ryzen 5 16GB RAM 1TB SSD",
    5: "Samsung Galaxy S24 smartphone 256GB storage",
    6: "Samsung Galaxy S24 256GB smartphone storage",
    7: "Apple iPhone 15 smartphone 128GB storage",
    8: "Sony wireless Bluetooth headphones noise cancelling",
    9: "Sony wireless headphones Bluetooth noise cancelling",
    10: "Boat wireless earbuds Bluetooth sound",
    11: "Nike running shoes comfortable sports footwear",
    12: "Adidas running shoes comfortable sports footwear"
}


# --------------------------------------------------
# 2. TEXT PREPROCESSING
# --------------------------------------------------

def tokenize(text):

    text = text.lower()

    words = re.findall(r"[a-z0-9]+", text)

    return set(words)


token_sets = {
    product_id: tokenize(description)
    for product_id, description in products.items()
}


# --------------------------------------------------
# 3. EXACT JACCARD SIMILARITY
# --------------------------------------------------

def jaccard_similarity(set1, set2):

    union = set1 | set2

    if not union:
        return 0

    return len(set1 & set2) / len(union)


# --------------------------------------------------
# 4. MINHASH
# --------------------------------------------------

def stable_hash(token, seed):

    value = str(seed) + ":" + token

    return int(
        hashlib.sha256(value.encode()).hexdigest(),
        16
    )


def minhash_signature(tokens, num_hashes=64):

    signature = []

    for seed in range(num_hashes):

        minimum = min(
            stable_hash(token, seed)
            for token in tokens
        )

        signature.append(minimum)

    return signature


signatures = {
    product_id: minhash_signature(tokens)
    for product_id, tokens in token_sets.items()
}


def minhash_similarity(sig1, sig2):

    matches = sum(
        a == b for a, b in zip(sig1, sig2)
    )

    return matches / len(sig1)


# --------------------------------------------------
# 5. LOCALITY SENSITIVE HASHING (LSH)
# --------------------------------------------------

def find_lsh_candidates(signatures, bands=16):

    rows = len(next(iter(signatures.values()))) // bands

    buckets = {}

    for product_id, signature in signatures.items():

        for band in range(bands):

            start = band * rows
            end = start + rows

            band_values = tuple(signature[start:end])

            key = (band, band_values)

            buckets.setdefault(key, []).append(product_id)

    candidates = set()

    for product_ids in buckets.values():

        if len(product_ids) > 1:

            for pair in itertools.combinations(
                sorted(product_ids), 2
            ):

                candidates.add(pair)

    return candidates


lsh_candidates = find_lsh_candidates(signatures)


# --------------------------------------------------
# 6. SIMHASH
# --------------------------------------------------

def simhash(tokens, bits=64):

    vector = [0] * bits

    for token in tokens:

        hashed = stable_hash(token, 999)

        for bit in range(bits):

            if (hashed >> bit) & 1:
                vector[bit] += 1
            else:
                vector[bit] -= 1

    fingerprint = 0

    for bit in range(bits):

        if vector[bit] >= 0:
            fingerprint |= (1 << bit)

    return fingerprint


simhash_values = {
    product_id: simhash(tokens)
    for product_id, tokens in token_sets.items()
}


def hamming_distance(hash1, hash2):

    return bin(hash1 ^ hash2).count("1")


def simhash_similarity(hash1, hash2):

    distance = hamming_distance(hash1, hash2)

    return 1 - distance / 64


# --------------------------------------------------
# 7. MAIN PROGRAM
# --------------------------------------------------

def main():

    print("SESSION 17: MINHASH, LSH AND SIMHASH")
    print("=" * 55)

    print("\n1. PRODUCT DATA")
    print("-" * 55)

    print("Total product listings:", len(products))

    for product_id, description in products.items():

        print("Product", product_id, ":", description)

    # Exact comparison
    print("\n2. EXACT JACCARD SIMILARITY")
    print("-" * 55)

    pairs = list(
        itertools.combinations(products.keys(), 2)
    )

    exact_results = {}

    for id1, id2 in pairs:

        score = jaccard_similarity(
            token_sets[id1],
            token_sets[id2]
        )

        exact_results[(id1, id2)] = score

    exact_duplicates = [
        pair for pair, score in exact_results.items()
        if score >= 0.50
    ]

    print("Total pairs compared:", len(pairs))
    print("Pairs with Jaccard similarity >= 0.50:",
          len(exact_duplicates))

    for pair in exact_duplicates:

        print(
            pair,
            "Similarity:",
            round(exact_results[pair], 3)
        )

    # MinHash comparison
    print("\n3. MINHASH SIMILARITY")
    print("-" * 55)

    print("Hash functions: 64")

    for pair in exact_duplicates:

        id1, id2 = pair

        estimate = minhash_similarity(
            signatures[id1],
            signatures[id2]
        )

        exact = exact_results[pair]

        print(
            pair,
            "Exact:", round(exact, 3),
            "MinHash:", round(estimate, 3),
            "Error:", round(abs(exact - estimate), 3)
        )

    # LSH
    print("\n4. LSH CANDIDATE DETECTION")
    print("-" * 55)

    print("Bands: 16")
    print("Rows per band: 4")
    print("Candidate pairs:", len(lsh_candidates))

    for pair in sorted(lsh_candidates):

        print(
            pair,
            "Exact similarity:",
            round(exact_results[pair], 3)
        )

    # False candidates
    false_candidates = [
        pair for pair in lsh_candidates
        if exact_results[pair] < 0.50
    ]

    print("False candidate pairs:", len(false_candidates))

    # SimHash
    print("\n5. SIMHASH SIMILARITY")
    print("-" * 55)

    simhash_candidates = []

    for pair in pairs:

        id1, id2 = pair

        distance = hamming_distance(
            simhash_values[id1],
            simhash_values[id2]
        )

        similarity = simhash_similarity(
            simhash_values[id1],
            simhash_values[id2]
        )

        if similarity >= 0.80:

            simhash_candidates.append(pair)

            print(
                pair,
                "Hamming distance:", distance,
                "Similarity:", round(similarity, 3)
            )

    print("SimHash candidate pairs:",
          len(simhash_candidates))

    # Threshold comparison
    print("\n6. SIMHASH THRESHOLD COMPARISON")
    print("-" * 55)

    for threshold in [0.70, 0.80, 0.90]:

        count = 0

        for pair in pairs:

            id1, id2 = pair

            score = simhash_similarity(
                simhash_values[id1],
                simhash_values[id2]
            )

            if score >= threshold:
                count += 1

        print(
            "Threshold:", threshold,
            "Candidate pairs:", count
        )

    # Summary
    print("\n7. FINAL SUMMARY")
    print("-" * 55)

    print("Product listings:", len(products))
    print("Total possible pairs:", len(pairs))
    print("Exact similar pairs:", len(exact_duplicates))
    print("MinHash functions: 64")
    print("LSH candidate pairs:", len(lsh_candidates))
    print("SimHash candidate pairs:", len(simhash_candidates))
    print("LSH false candidates:", len(false_candidates))

    print("\nSESSION 17 COMPLETED")
    print("=" * 55)


if __name__ == "__main__":
    main()
