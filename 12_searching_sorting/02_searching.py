"""
Stage 12 — Searching Algorithms
Run: python3 12_searching_sorting/02_searching.py

Topics:
- Linear search: check each item in turn. Works on ANY list. O(n).
- Binary search: repeatedly halve a SORTED list. O(log n).
- Binary search requires the list to be sorted first — that is the trade-off.
- Returning an index (-1 = not found) is a common convention.
"""

# --- Examples ---

# LINEAR SEARCH — O(n)
def linear_search(items, target):
    for i, x in enumerate(items):
        if x == target:
            return i              # found: return the index
    return -1                     # not found

print(linear_search([4, 8, 15, 16, 23], 15))   # 2
print(linear_search([4, 8, 15, 16, 23], 99))   # -1

# BINARY SEARCH — O(log n), list MUST be sorted
def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        elif items[mid] < target:
            low = mid + 1         # discard the left half
        else:
            high = mid - 1        # discard the right half
    return -1

data = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(binary_search(data, 23))   # 5
print(binary_search(data, 10))   # -1


# --- TODO 1 ---
# Modify linear_search into count_occurrences(items, target) that returns HOW MANY
# times target appears (not just the first index). Test on [1, 2, 2, 3, 2].

# --- TODO 2 ---
# Write binary_search_recursive(items, target, low, high) that does the same job
# as binary_search but calls itself instead of looping.

# --- TODO 3 ---
# Add a counter to both searches (number of comparisons made). Search for the LAST
# element of a 1000-item sorted list with each. Compare the comparison counts —
# this is O(n) vs O(log n) made concrete.
