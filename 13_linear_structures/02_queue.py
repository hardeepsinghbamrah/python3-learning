"""
Stage 13 — Queues
Run: python3 13_linear_structures/02_queue.py

Topics:
- A QUEUE is FIFO: First In, First Out (like a line at a shop).
    enqueue(x) - add to the back
    dequeue()  - remove and return the front
- DON'T use list.pop(0) for a queue: removing from the front of a list is O(n)
  because every other item must shift down. Use collections.deque -> O(1) both ends.
- A DEQUE (double-ended queue) lets you add/remove at BOTH ends.
- Uses: task scheduling, print queues, BFS graph traversal, buffering.
"""

from collections import deque

# --- Examples ---

# Queue with deque: append() to the back, popleft() from the front. Both O(1).
queue = deque()
queue.append("first")     # enqueue
queue.append("second")
queue.append("third")
print(queue.popleft())    # 'first'  (FIFO)
print(queue.popleft())    # 'second'

# A small Queue class wrapping deque.
class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)

q = Queue()
for name in ["Ada", "Bob", "Cal"]:
    q.enqueue(name)
print(q.dequeue(), q.dequeue(), len(q))   # Ada Bob 1

# A deque can act as both stack and queue.
d = deque([1, 2, 3])
d.appendleft(0)           # -> deque([0, 1, 2, 3])
d.append(4)               # -> deque([0, 1, 2, 3, 4])
print(d.popleft(), d.pop())   # 0 4


# --- TODO 1 ---
# Simulate a printer queue. Enqueue 3 documents, then dequeue and print
# "Printing: <name>" for each until the queue is empty.

# --- TODO 2 ---
# Write a CircularQueue class with a FIXED capacity (e.g. 3). enqueue() onto a full
# queue should raise (or refuse). Track size yourself; reuse a list of fixed length
# with front/rear indices that wrap using % capacity.

# --- TODO 3 ---
# Use a deque to check if a word is a palindrome by comparing the two ends inward:
# popleft() and pop() must match each step. Compare difficulty vs the stack version.
