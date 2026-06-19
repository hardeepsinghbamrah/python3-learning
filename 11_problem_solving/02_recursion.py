"""
Stage 11 — Recursion
Run: python3 11_problem_solving/02_recursion.py

Topics:
- Recursion = a function that calls itself on a smaller version of the problem.
- Every recursion needs:
    1. a BASE CASE   - the smallest input, solved directly (stops the recursion).
    2. a RECURSIVE CASE - reduce the problem and call yourself.
- The call stack: each call waits for the inner call to return.
- Recursion vs iteration: many loops can be written recursively and vice versa.
- Watch out: missing/incorrect base case -> infinite recursion -> RecursionError.
"""

# --- Examples ---

# FACTORIAL: n! = n * (n-1)!   ; base case 0! = 1
def factorial(n):
    if n == 0:              # base case
        return 1
    return n * factorial(n - 1)   # recursive case

print(factorial(5))         # 120

# SUM of a list, recursively.
def rec_sum(items):
    if not items:           # base case: empty list
        return 0
    return items[0] + rec_sum(items[1:])

print(rec_sum([1, 2, 3, 4]))      # 10

# FIBONACCI: 0, 1, 1, 2, 3, 5, 8 ...  (two base cases)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print([fib(i) for i in range(8)])  # [0, 1, 1, 2, 3, 5, 8, 13]


# --- TODO 1 ---
# Write power(base, exp) recursively so power(2, 5) == 32.
# Base case: any number to the power 0 is 1.

# --- TODO 2 ---
# Write gcd(a, b) using Euclid's algorithm recursively:
#   gcd(a, 0) = a ;  otherwise gcd(a, b) = gcd(b, a % b).
# Test: gcd(48, 18) should be 6.

# --- TODO 3 ---
# Write reverse_string(s) recursively (no slicing tricks like s[::-1]).
# Hint: reverse of "abc" is reverse of "bc" + "a".

# --- TODO 4 (challenge) ---
# Towers of Hanoi: print the moves to shift n disks from peg 'A' to peg 'C'
# using 'B' as spare. def hanoi(n, src, dst, spare). For n=3 there are 7 moves.
