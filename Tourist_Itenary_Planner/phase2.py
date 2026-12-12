# PHASE 2 – STRUCTURED DATA REPRESENTATION

# Structured representation of tourist destination

class TouristDestination:
    def __init__(self, place, city, cost, time, rating, category):
        self.place = place
        self.city = city
        self.cost = cost
        self.time = time
        self.rating = rating
        self.category = category

    def display(self):
        print(f"{self.place} | {self.city} | ₹{self.cost} | {self.time} | Rating: {self.rating} | {self.category}")


# Sample structured records
destinations = [
    TouristDestination("Goa Beaches", "Goa", 5000, "8 hrs", 4.8, "Beach"),
    TouristDestination("Ladakh Mountains", "Ladakh", 12000, "2 days", 4.9, "Adventure"),
    TouristDestination("Mysore Palace", "Mysore", 2500, "3 hrs", 4.8, "Historical")
]

print("STRUCTURED TOURIST DATA")
print("-" * 70)

for d in destinations:
    d.display()
    # BINARY TREE IMPLEMENTATION

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# Create hierarchical tree
root = TreeNode("Tourist Destinations")

root.left = TreeNode("Historical")
root.right = TreeNode("Nature")

root.left.left = TreeNode("Mysore Palace")
root.left.right = TreeNode("Jaipur Fort")

root.right.left = TreeNode("Coorg Hills")
root.right.right = TreeNode("Ooty Lake")

print("\nBINARY TREE CREATED SUCCESSFULLY")
# TREE TRAVERSALS

def inorder(node):
    if node:
        inorder(node.left)
        print(node.value)
        inorder(node.right)


def preorder(node):
    if node:
        print(node.value)
        preorder(node.left)
        preorder(node.right)


def postorder(node):
    if node:
        postorder(node.left)
        postorder(node.right)
        print(node.value)


print("\nINORDER TRAVERSAL")
inorder(root)

print("\nPREORDER TRAVERSAL")
preorder(root)

print("\nPOSTORDER TRAVERSAL")
postorder(root)
# BINARY SEARCH TREE IMPLEMENTATION

class BSTNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def insert(node, value):
    if node is None:
        return BSTNode(value)

    if value < node.value:
        node.left = insert(node.left, value)
    else:
        node.right = insert(node.right, value)

    return node


def search(node, value):
    if node is None:
        return False

    if node.value == value:
        return True

    if value < node.value:
        return search(node.left, value)

    return search(node.right, value)


# Create BST
bst_root = None

places = [
    "Goa Beaches",
    "Ladakh Mountains",
    "Mysore Palace",
    "New York City",
    "Swiss Alps"
]

for p in places:
    bst_root = insert(bst_root, p)

print("\nBST SEARCH RESULTS")
print("Searching Goa Beaches:", search(bst_root, "Goa Beaches"))
print("Searching Paris:", search(bst_root, "Paris"))
# GRAPH REPRESENTATION USING ADJACENCY LIST

# GRAPH REPRESENTATION USING ADJACENCY LIST

graph = {
    "Mysore": ["Coorg", "Hampi"],
    "Coorg": ["Ooty", "Manali"],
    "Ooty": ["Goa"],
    "Hampi": ["Goa"],
    "Manali": ["Ladakh"],
    "Ladakh": [],
    "Goa": []
}

print("\nGRAPH (ADJACENCY LIST)")

for place, connections in graph.items():
    print(f"{place} -> {connections}")
    # BFS TRAVERSAL

from collections import deque


def bfs(graph, start):
    visited = set()
    queue = deque([start])

    print("\nBFS TRAVERSAL")

    while queue:
        node = queue.popleft()

        if node not in visited:
            print(node)
            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)


# Start BFS from Mysore
bfs(graph, "Mysore")
# FINAL SUMMARY OF PHASE 2

print("\n" + "=" * 60)
print("PHASE 2 COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nModules Implemented:")
print("1. Structured Tourist Data Representation")
print("2. Binary Tree")
print("3. Tree Traversals (Inorder, Preorder, Postorder)")
print("4. Binary Search Tree (BST)")
print("5. BST Search Operation")
print("6. Graph using Adjacency List")
print("7. BFS Traversal for Route Exploration")

print("\nObjective Achieved:")
print("Tourist destinations are now stored, searched, and connected efficiently")
print("using Trees and Graphs for route planning and itinerary generation.")

print("\nTourist Itinerary Planner – Phase 2 execution completed.")