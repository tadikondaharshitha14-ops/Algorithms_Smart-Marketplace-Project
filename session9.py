text = "banana"

# Create all suffixes
suffixes = []

for i in range(len(text)):
    suffixes.append((text[i:], i))

# Sort suffixes
suffixes.sort()

# Create suffix array
suffix_array = []

for suffix, index in suffixes:
    suffix_array.append(index)

print("Original String:", text)

print("\nSorted Suffixes:")
for suffix, index in suffixes:
    print(index, suffix)

print("\nSuffix Array:")
print(suffix_array)


# Calculate LCP
def find_lcp(a, b):
    count = 0

    for i in range(min(len(a), len(b))):
        if a[i] == b[i]:
            count += 1
        else:
            break

    return count


lcp = [0]

for i in range(1, len(suffixes)):
    value = find_lcp(suffixes[i - 1][0], suffixes[i][0])
    lcp.append(value)

print("\nLCP Array:")
print(lcp)


# Substring Search
pattern = "ana"
positions = []

for i in range(len(text)):
    if text.startswith(pattern, i):
        positions.append(i)

print("\nSearching for:", pattern)
print("Pattern found at positions:", positions)
# DC3 Guided Trace

print("\nDC3 Guided Trace")

mod0 = []
mod12 = []

for i in range(len(text)):
    if i % 3 == 0:
        mod0.append(i)
    else:
        mod12.append(i)

print("Positions with remainder 0:", mod0)
print("Positions with remainder 1 or 2:", mod12)

print("\nSample suffixes:")
for i in mod12:
    print("Position", i, ":", text[i:])

print("\nDC3 uses these groups to construct the suffix array.")
print("It uses sorting, ranking, and merging.")
print("Time Complexity: O(n)")