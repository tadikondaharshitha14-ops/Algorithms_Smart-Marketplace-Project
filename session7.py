# SESSION 7: RANGE QUERIES AND LAZY UPDATES

# Fenwick Tree
class FenwickTree:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)

    def update(self, index, value):
        index += 1
        while index <= self.n:
            self.tree[index] += value
            index += index & -index

    def prefix_sum(self, index):
        total = 0
        index += 1
        while index > 0:
            total += self.tree[index]
            index -= index & -index
        return total

    def range_sum(self, left, right):
        if left > right:
            return 0
        result = self.prefix_sum(right)
        if left > 0:
            result -= self.prefix_sum(left - 1)
        return result


# Lazy Segment Tree
class SegmentTree:
    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)
        self.lazy = [0] * (4 * self.n)
        self.build(arr, 1, 0, self.n - 1)

    def build(self, arr, node, start, end):
        if start == end:
            self.tree[node] = arr[start]
            return

        mid = (start + end) // 2
        self.build(arr, node * 2, start, mid)
        self.build(arr, node * 2 + 1, mid + 1, end)
        self.tree[node] = (
            self.tree[node * 2] + self.tree[node * 2 + 1]
        )

    def push(self, node, start, end):
        if self.lazy[node] != 0:
            value = self.lazy[node]
            self.tree[node] += (end - start + 1) * value

            if start != end:
                self.lazy[node * 2] += value
                self.lazy[node * 2 + 1] += value

            self.lazy[node] = 0

    def update(self, node, start, end, left, right, value):
        self.push(node, start, end)

        if start > right or end < left:
            return

        if left <= start and end <= right:
            self.lazy[node] += value
            self.push(node, start, end)
            return

        mid = (start + end) // 2
        self.update(node * 2, start, mid, left, right, value)
        self.update(node * 2 + 1, mid + 1, end, left, right, value)

        self.tree[node] = (
            self.tree[node * 2] + self.tree[node * 2 + 1]
        )

    def query(self, node, start, end, left, right):
        self.push(node, start, end)

        if start > right or end < left:
            return 0

        if left <= start and end <= right:
            return self.tree[node]

        mid = (start + end) // 2
        a = self.query(node * 2, start, mid, left, right)
        b = self.query(node * 2 + 1, mid + 1, end, left, right)

        return a + b


# Testing
sales = [10, 20, 30, 40, 50]

fenwick = FenwickTree(len(sales))

for i in range(len(sales)):
    fenwick.update(i, sales[i])

print("Fenwick Tree")
print("Sales from day 2 to day 4:", fenwick.range_sum(1, 3))

segment = SegmentTree(sales)

print("\nLazy Segment Tree")
print("Original total:", segment.query(1, 0, 4, 0, 4))

segment.update(1, 0, 4, 1, 3, 5)

print("After adding 5 to days 2 to 4:")
print("Updated total:", segment.query(1, 0, 4, 0, 4))
print("Updated range sum:", segment.query(1, 0, 4, 1, 3))
# RANDOMISED TESTING

import random
import time

random.seed(10)

values = [random.randint(1, 50) for _ in range(10)]
original = values.copy()

tree = SegmentTree(values)

print("\nRandomised Testing")

for test in range(100):
    left = random.randint(0, 9)
    right = random.randint(left, 9)
    update_value = random.randint(1, 10)

    # Update both the normal list and segment tree
    tree.update(1, 0, 9, left, right, update_value)

    for i in range(left, right + 1):
        values[i] += update_value

    # Compare the results
    expected = sum(values[left:right + 1])
    actual = tree.query(1, 0, 9, left, right)

    if expected != actual:
        print("Test Failed")
        break
else:
    print("100 random tests passed!")

# Boundary testing
print("Single element sum:", tree.query(1, 0, 9, 0, 0))
print("Full range sum:", tree.query(1, 0, 9, 0, 9))
print("Empty range sum:", tree.query(1, 0, 9, 5, 4))

# Simple operation-time comparison
start = time.perf_counter()

for _ in range(1000):
    sum(values[0:5])

normal_time = time.perf_counter() - start

start = time.perf_counter()

for _ in range(1000):
    tree.query(1, 0, 9, 0, 4)

tree_time = time.perf_counter() - start

print("Normal list query time:", round(normal_time, 6))
print("Segment tree query time:", round(tree_time, 6))