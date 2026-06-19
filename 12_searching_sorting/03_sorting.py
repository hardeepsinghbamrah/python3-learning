"""
Stage 12 — Sorting Algorithms
Run: python3 12_searching_sorting/03_sorting.py

Topics:
- Sorting = arranging items in order. The classic algorithms to know:
    Bubble    - swap adjacent out-of-order pairs, repeat.    O(n^2)
    Selection - find the smallest, put it in front, repeat.  O(n^2)
    Insertion - grow a sorted prefix, insert each new item.  O(n^2), fast when nearly sorted
    Merge     - split in half, sort each, merge.             O(n log n)
    Quick     - pick a pivot, partition around it, recurse.  O(n log n) average
- "Stable" sort keeps equal items in their original relative order.
- In real code you use Python's built-in sorted() / list.sort() (Timsort, O(n log n)).
  You implement these by hand to UNDERSTAND how sorting works, not to use them.
"""

# --- Examples ---

# BUBBLE SORT — repeatedly swap neighbours that are in the wrong order.
def bubble_sort(items):
    a = items[:]                       # work on a copy
    n = len(a)
    for i in range(n):
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]   # swap
    return a

print(bubble_sort([5, 1, 4, 2, 8]))    # [1, 2, 4, 5, 8]

# SELECTION SORT — find the minimum, swap it to the front, repeat.
def selection_sort(items):
    a = items[:]
    for i in range(len(a)):
        min_idx = i
        for j in range(i + 1, len(a)):
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
    return a

print(selection_sort([29, 10, 14, 37, 13]))  # [10, 13, 14, 29, 37]

# MERGE SORT — divide and conquer, O(n log n).
def merge_sort(items):
    if len(items) <= 1:                # base case
        return items
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)

def _merge(left, right):
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

print(merge_sort([38, 27, 43, 3, 9, 82, 10]))  # [3, 9, 10, 27, 38, 43, 82]


# --- TODO 1 ---
# Implement insertion_sort(items): grow a sorted region at the front by taking each
# next item and shifting it left until it sits in the right place. Test on [5, 2, 9, 1, 6].

# --- TODO 2 ---
# Implement quick_sort(items) recursively: pick a pivot (e.g. the last element),
# build a list of items < pivot and items >= pivot, sort each, and combine.

# --- TODO 3 ---
# Add a swap counter to bubble_sort and selection_sort. Sort the SAME list with both.
# Which makes fewer swaps? Why? (Selection sort does at most n swaps.)

# --- TODO 4 ---
# Verify your sorts agree with Python's built-in sorted() on 5 random lists.
# Hint: import random; random.sample(range(100), 10).
