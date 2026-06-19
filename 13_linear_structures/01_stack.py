"""
Stage 13 — Stacks
Run: python3 13_linear_structures/01_stack.py

Topics:
- A STACK is LIFO: Last In, First Out (like a stack of plates).
- Core operations (all O(1)):
    push(x)  - add to the top
    pop()    - remove and return the top
    peek()   - look at the top without removing
    is_empty()
- A Python list IS a stack: append() = push, pop() = pop from the end.
- Uses: undo history, browser back button, function call stack, expression
  evaluation, checking balanced brackets.
"""

# --- Examples ---

# A stack using a plain list (the Pythonic way).
stack = []
stack.append("a")        # push
stack.append("b")
stack.append("c")
print(stack)             # ['a', 'b', 'c']  (top is the right end)
print(stack.pop())       # 'c'  (last in, first out)
print(stack[-1])         # 'b'  (peek)

# Wrapping it in a class makes the intent explicit.
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)

s = Stack()
s.push(1); s.push(2); s.push(3)
print(len(s), s.pop(), s.peek())   # 3 3 2

# Classic use: are the brackets balanced?  "(a[b]{c})" -> True, "(]" -> False
def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

print(balanced("(a[b]{c})"))   # True
print(balanced("(]"))          # False


# --- TODO 1 ---
# Use a Stack to reverse a list [1, 2, 3, 4] -> [4, 3, 2, 1].
# Push every item, then pop them all into a new list.

# --- TODO 2 ---
# Write is_palindrome(word) using a stack: push every character, then pop them off
# and compare with the original order. "level" -> True, "python" -> False.

# --- TODO 3 ---
# The balanced() function ignores non-bracket characters — good. Extend it to RETURN
# the index of the first mismatched bracket instead of just False (so you can point
# at where the error is). Return -1 when balanced.
