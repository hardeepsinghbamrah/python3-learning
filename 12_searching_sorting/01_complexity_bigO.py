"""
Stage 12 — Algorithm Complexity (Big-O)
Run: python3 12_searching_sorting/01_complexity_bigO.py

Topics:
- Why measure with Big-O instead of seconds? Seconds depend on the machine;
  Big-O describes how the work GROWS as the input size n grows.
- Common growth rates, best to worst:
    O(1)        constant     - independent of n          (array index)
    O(log n)    logarithmic  - halves each step           (binary search)
    O(n)        linear       - one pass                    (linear search)
    O(n log n)  linearithmic - good sorts                  (merge/quick sort)
    O(n^2)      quadratic    - nested loop over n          (bubble sort)
    O(2^n)      exponential  - doubles each step           (naive fib)
- We care about the WORST case and drop constants: O(2n + 5) -> O(n).
- Space complexity = extra memory used, measured the same way.
"""

import time

# --- Examples ---

# O(1): one operation regardless of list size.
def first_item(items):
    return items[0]

# O(n): must look at every item once.
def contains(items, target):
    for x in items:
        if x == target:
            return True
    return False

# O(n^2): a loop inside a loop -> count of all pairs.
def count_pairs(items):
    count = 0
    for _ in items:
        for _ in items:
            count += 1
    return count

print(count_pairs([1, 2, 3]))     # 9  (3 * 3)

# Seeing growth in real time: O(n^2) work for n and 2n.
def timed(n):
    start = time.perf_counter()
    count_pairs(list(range(n)))
    return time.perf_counter() - start

t1 = timed(1000)
t2 = timed(2000)
print(f"n=1000: {t1:.4f}s   n=2000: {t2:.4f}s   (~4x slower, not 2x)")


# --- TODO 1 ---
# For each function below, write its Big-O as a comment and one sentence why:
#   (a) return items[len(items) // 2]
#   (b) for x in items: for y in items: print(x, y)
#   (c) while n > 1: n = n // 2

# --- TODO 2 ---
# has_duplicate(items) returns True if any value appears twice.
# Write a SIMPLE O(n^2) version with nested loops first.
# Then write a FASTER O(n) version using a set. Confirm both agree.

# --- TODO 3 ---
# Use the timed() pattern to measure count_pairs at n = 1000, 2000, 4000.
# Roughly how does the time scale when n doubles? Does it match O(n^2)?
