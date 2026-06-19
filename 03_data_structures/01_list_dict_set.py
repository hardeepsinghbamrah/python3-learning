"""
Stage 3 — Data Structures
Run: python3 03_data_structures/01_list_dict_set.py
"""

# LIST — ordered, mutable, allows duplicates
fruits = ["apple", "banana", "cherry"]
fruits.append("date")
print(fruits[0], fruits[-1])      # first, last
print(fruits[1:3])                # slice
print(sorted(fruits))

# TUPLE — ordered, immutable
point = (10, 20)
x, y = point                       # unpacking
print(x, y)

# DICT — key/value pairs
user = {"name": "Ada", "age": 30}
user["email"] = "ada@example.com"
print(user["name"])
print(user.get("phone", "N/A"))    # default if missing
for key, value in user.items():
    print(key, "->", value)

# SET — unique items, unordered
nums = {1, 2, 2, 3, 3, 3}
print(nums)                        # {1, 2, 3}

# LIST COMPREHENSION
squares = [n * n for n in range(1, 6)]
print(squares)


# --- TODO 1 ---
# Given names = ["alice", "bob", "carol"], create a new list with each name in UPPERCASE
# using a list comprehension.

# --- TODO 2 ---
# Given a sentence "the quick brown fox jumps over the lazy dog",
# build a dict where each word maps to its length. e.g. {"the": 3, "quick": 5, ...}
# Hint: use sentence.split() and a dict comprehension.

# --- TODO 3 ---
# Given numbers = [1, 2, 2, 3, 4, 4, 5], find the unique numbers (use a set).
