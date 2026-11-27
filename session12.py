
import math

# SESSION 12: MO'S ALGORITHM AND SQRT DECOMPOSITION

arr = [1, 2, 1, 3, 2, 4, 1, 3]

print("Original Array:", arr)

# Mo's Algorithm

queries = [(0, 3), (1, 5), (2, 7)]
block_size = int(math.sqrt(len(arr)))

sorted_queries = []

for i, (left, right) in enumerate(queries):
    sorted_queries.append(
        (left // block_size, right, left, i)
    )

sorted_queries.sort()

answers = [0] * len(queries)
frequency = {}
current_left = 0
current_right = -1
distinct = 0

def add(position):
    global distinct
    value = arr[position]
    frequency[value] = frequency.get(value, 0) + 1

    if frequency[value] == 1:
        distinct += 1

def remove(position):
    global distinct
    value = arr[position]
    frequency[value] -= 1

    if frequency[value] == 0:
        distinct -= 1

for _, right, left, index in sorted_queries:

    while current_left > left:
        current_left -= 1
        add(current_left)

    while current_right < right:
        current_right += 1
        add(current_right)

    while current_left < left:
        remove(current_left)
        current_left += 1

    while current_right > right:
        remove(current_right)
        current_right -= 1

    answers[index] = distinct

print("\nMo's Algorithm")

for i, query in enumerate(queries):
    print("Query", query, "Distinct elements:", answers[i])

# Square-Root Decomposition

print("\nSquare-Root Decomposition")

n = len(arr)
blocks = [0] * math.ceil(n / block_size)

for i in range(n):
    blocks[i // block_size] += arr[i]

print("Block sums:", blocks)

def range_sum(left, right):
    total = 0

    while left <= right and left % block_size != 0:
        total += arr[left]
        left += 1

    while left + block_size - 1 <= right:
        total += blocks[left // block_size]
        left += block_size

    while left <= right:
        total += arr[left]
        left += 1

    return total

print("Sum from index 1 to 5:", range_sum(1, 5))

# Normal method comparison

print("\nNormal Method")
print("Sum from index 1 to 5:", sum(arr[1:6]))

print("\nSession 12 demonstration completed!")
