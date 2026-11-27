class Node:
    def __init__(self, key, value, left=None, right=None):
        self.key = key
        self.value = value
        self.left = left
        self.right = right


def insert(root, key, value):
    if root is None:
        return Node(key, value)

    if key == root.key:
        return Node(key, value, root.left, root.right)

    if key < root.key:
        return Node(root.key, root.value,
                    insert(root.left, key, value), root.right)

    return Node(root.key, root.value,
                root.left, insert(root.right, key, value))


def search(root, key):
    if root is None:
        return None

    if key == root.key:
        return root.value

    if key < root.key:
        return search(root.left, key)

    return search(root.right, key)


# Version 0: Original catalogue
version0 = None
version0 = insert(version0, 10, "Laptop")
version0 = insert(version0, 20, "Mobile")
version0 = insert(version0, 30, "Tablet")

# Version 1: Update product 20
version1 = insert(version0, 20, "Smartphone")

# Version 2: Add a new product
version2 = insert(version1, 40, "Headphones")

print("Persistent Catalogue Snapshots")

print("\nVersion 0:")
print("Product 20:", search(version0, 20))

print("\nVersion 1:")
print("Product 20:", search(version1, 20))

print("\nVersion 2:")
print("Product 20:", search(version2, 20))
print("Product 40:", search(version2, 40))

print("\nOld versions remain unchanged!")
# Comparison with Full Snapshot Copying

print("\nFull Snapshot Copying")

catalogue0 = {10: "Laptop", 20: "Mobile", 30: "Tablet"}

catalogue1 = catalogue0.copy()
catalogue1[20] = "Smartphone"

catalogue2 = catalogue1.copy()
catalogue2[40] = "Headphones"

print("Version 0:", catalogue0)
print("Version 1:", catalogue1)
print("Version 2:", catalogue2)

print("\nFull copies create separate catalogue copies.")
print("Path copying shares unchanged nodes.")