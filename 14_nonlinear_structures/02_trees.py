"""
Stage 14 — Trees & Binary Search Trees
Run: python3 14_nonlinear_structures/02_trees.py

Topics:
- A TREE is a hierarchy of nodes: one ROOT, each node has CHILDREN, no cycles.
  Vocabulary: root, parent, child, leaf (no children), height, subtree.
- A BINARY tree: each node has at most two children (left, right).
- A BINARY SEARCH TREE (BST) keeps order: for every node,
    everything in the LEFT subtree < node < everything in the RIGHT subtree.
  -> search/insert is O(log n) when the tree is balanced.
- TRAVERSALS (visiting every node):
    in-order   (left, node, right)  -> for a BST, gives sorted order
    pre-order  (node, left, right)  -> good for copying a tree
    post-order (left, right, node)  -> good for deleting a tree
"""

# --- Examples ---

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, value):
        self.root = self._insert(self.root, value)

    def _insert(self, node, value):
        if node is None:                 # found the empty spot -> place it
            return TreeNode(value)
        if value < node.value:
            node.left = self._insert(node.left, value)
        else:
            node.right = self._insert(node.right, value)
        return node

    def contains(self, value):
        node = self.root
        while node is not None:
            if value == node.value:
                return True
            node = node.left if value < node.value else node.right
        return False

    def in_order(self):                  # recursive traversal -> sorted list
        result = []
        def walk(node):
            if node is None:
                return
            walk(node.left)
            result.append(node.value)
            walk(node.right)
        walk(self.root)
        return result

tree = BST()
for v in [50, 30, 70, 20, 40, 60, 80]:
    tree.insert(v)
print(tree.in_order())     # [20, 30, 40, 50, 60, 70, 80]  (sorted!)
print(tree.contains(60))   # True
print(tree.contains(99))   # False


# --- TODO 1 ---
# Add pre_order() and post_order() methods. For the tree above, pre-order should
# start with 50 (the root). Check the three traversals give different orders.

# --- TODO 2 ---
# Add height(self): the number of levels in the tree (an empty tree is 0, a single
# node is 1). Hint: 1 + max(height(left), height(right)), done recursively.

# --- TODO 3 ---
# Add count_leaves(self): how many nodes have no children. For the tree above it's 4
# (20, 40, 60, 80).

# --- TODO 4 (challenge) ---
# Add find_min(self) and find_max(self). In a BST the minimum is the leftmost node
# and the maximum is the rightmost — no full traversal needed.
