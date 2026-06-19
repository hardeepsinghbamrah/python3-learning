"""
Stage 15 — NumPy Arrays (a real-world array data structure)
Run: python3 15_numpy_pandas/01_numpy_arrays.py
Requires: pip install numpy

Topics:
- In Stages 11-14 you built data structures by hand. NumPy gives you a
  production-grade one: the ndarray (N-dimensional array).
- An ndarray stores items of ONE type in a single contiguous block of memory.
  That is why it is far faster and smaller than a Python list of numbers:
    + O(1) element access, cache-friendly, vectorized (no Python loop)
    - fixed dtype, fixed size (resizing makes a new array)
- VECTORIZATION: apply an operation to a whole array at once (a * 2), instead of
  looping. This is the main reason NumPy exists.
- Shapes & axes: 1-D (vector), 2-D (matrix). arr.shape, arr.ndim.
- NumPy also gives you sort/search built in (np.sort, np.searchsorted) — the same
  algorithms you wrote by hand in Stage 12, but compiled and fast.
"""

import numpy as np

# --- Examples ---

# Create arrays
a = np.array([1, 2, 3, 4])
print(a, a.dtype, a.shape)        # [1 2 3 4] int64 (4,)

zeros = np.zeros(3)               # [0. 0. 0.]
grid = np.arange(0, 10, 2)        # [0 2 4 6 8]
print(zeros, grid)

# Indexing & slicing — like lists, but also works in 2-D
m = np.array([[1, 2, 3],
              [4, 5, 6]])
print(m.shape, m.ndim)            # (2, 3) 2
print(m[0, 2], m[:, 1])           # 3   [2 5]   (column 1)

# VECTORIZED math — no loop, applies to every element
prices = np.array([100.0, 250.0, 75.0])
with_tax = prices * 1.18          # whole array at once
print(with_tax)                   # [118.  295.   88.5]

# Aggregations
print(prices.sum(), prices.mean(), prices.max())   # 425.0 141.66... 250.0

# Sorting & searching (Stage 12 algorithms, built in)
unsorted = np.array([5, 1, 4, 2, 8])
print(np.sort(unsorted))          # [1 2 4 5 8]
print(np.searchsorted(np.sort(unsorted), 4))   # 2  (binary search index)

# Boolean masking — select by condition (very common)
nums = np.array([3, 8, 1, 9, 4])
print(nums[nums > 4])             # [8 9]


# --- TODO 1 ---
# Create an array of the numbers 1..10. Without a Python loop, produce a new array
# of their squares, then print the sum of the squares.

# --- TODO 2 ---
# Given temps_c = np.array([0, 20, 37, 100]), convert ALL of them to Fahrenheit
# (F = C * 9/5 + 32) in one vectorized expression.

# --- TODO 3 ---
# Compare speed: sum the numbers 0..999_999 using (a) a Python for-loop over a list,
# and (b) np.arange(1_000_000).sum(). Time both with time.perf_counter(). NumPy
# should win by a lot — why? (Hint: contiguous memory + no per-item Python overhead.)

# --- TODO 4 ---
# From scores = np.array([55, 82, 47, 91, 63, 78]), use boolean masking to get all
# scores >= 60, and report how many passed.
