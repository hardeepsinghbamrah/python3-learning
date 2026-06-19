"""
Stage 13 — Linked Lists
Run: python3 13_linear_structures/03_linked_list.py

Topics:
- A LINKED LIST stores items in separate NODES. Each node holds a value and a
  reference ("next") to the following node. The list knows only its "head".
- Versus a Python list (a contiguous array):
    + insert/remove at the front is O(1) (just repoint references)
    - no index access: reaching item k is O(k), you must walk the chain
- SINGLY linked: each node points to the next.
  DOUBLY linked: each node points to next AND prev (walk both directions).
- This is the data structure that teaches you how references/pointers work.
"""

# --- Examples ---

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None          # reference to the next Node (or None at the end)

class LinkedList:
    def __init__(self):
        self.head = None

    def push_front(self, value):          # insert at the head — O(1)
        node = Node(value)
        node.next = self.head
        self.head = node

    def append(self, value):              # insert at the tail — O(n), must walk to the end
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def to_list(self):                    # walk the chain into a plain list
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    def find(self, value):                # O(n) search — no random access
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

ll = LinkedList()
ll.append(10)
ll.append(20)
ll.push_front(5)
print(ll.to_list())      # [5, 10, 20]
print(ll.find(20))       # True
print(ll.find(99))       # False


# --- TODO 1 ---
# Add a method length(self) that walks the chain and returns how many nodes it has.
# (Don't store a counter — practise traversing.)

# --- TODO 2 ---
# Add delete(self, value): remove the FIRST node whose value matches. Handle three
# cases: value is in the head, value is in the middle/end, value not present.

# --- TODO 3 ---
# Add reverse(self): reverse the links in place so the last node becomes the head.
# Hint: walk the list re-pointing each node.next to the previous node.

# --- TODO 4 (challenge) ---
# Add a `prev` reference to Node and turn this into a doubly linked list, so you can
# also walk it backwards. Add a to_list_reverse() that returns items tail-to-head.
