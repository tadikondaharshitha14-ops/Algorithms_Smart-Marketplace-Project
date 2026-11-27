# SESSION 11: HLD AND LINK-CUT TREE GUIDED TRACE

# Category hierarchy represented as a tree

tree = {
    1: [2, 3],
    2: [4, 5],
    3: [6, 7],
    4: [],
    5: [],
    6: [],
    7: []
}

values = {
    1: 10,
    2: 20,
    3: 30,
    4: 40,
    5: 50,
    6: 60,
    7: 70
}

print("Category Hierarchy")
print("Root Category: Electronics")
print("Children of 1:", tree[1])
print("Children of 2:", tree[2])

# Heavy-Light Decomposition guided trace

parent = {
    1: 0,
    2: 1,
    3: 1,
    4: 2,
    5: 2,
    6: 3,
    7: 3
}

depth = {
    1: 0,
    2: 1,
    3: 1,
    4: 2,
    5: 2,
    6: 2,
    7: 2
}

print("\nHeavy-Light Decomposition")
print("Parent of node 4:", parent[4])
print("Depth of node 4:", depth[4])

# Path query from node 4 to node 7
path = [4, 2, 1, 3, 7]

total = 0

for node in path:
    total += values[node]

print("Path from node 4 to node 7:", path)
print("Path sum:", total)

# Link-Cut Tree guided trace

print("\nLink-Cut Tree Guided Trace")

edges = [(1, 2), (1, 3), (2, 4), (2, 5)]

print("Initial connections:", edges)

# Link operation
edges.append((3, 6))
print("After linking node 6 to node 3:", edges)

# Cut operation
edges.remove((2, 5))
print("After cutting node 5 from node 2:", edges)

print("\nHLD and Link-Cut Tree demonstration completed!")