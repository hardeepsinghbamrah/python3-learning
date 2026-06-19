"""
Stage 11 — Problem Solving (the method before the code)
Run: python3 11_problem_solving/01_problem_solving_method.py

Topics:
- A repeatable method for any programming problem:
    1. UNDERSTAND   - restate the problem, list inputs and outputs.
    2. EXAMPLES     - work 2-3 examples by hand, include edge cases.
    3. PLAN         - write the steps in plain English (pseudocode).
    4. CODE         - translate the pseudocode into Python.
    5. TEST         - run your examples; fix where output is wrong.
- Pseudocode: language-independent steps. No Python syntax needed.
- Tracing / dry run: step through code by hand, tracking each variable.
- Algorithm = a finite list of unambiguous steps that solves a problem.
"""

# --- Examples ---

# PROBLEM: find the largest number in a list.
#
# UNDERSTAND: input = list of numbers; output = the single biggest number.
# EXAMPLE:    [3, 9, 2, 7]  ->  9
# PLAN (pseudocode):
#     set biggest = first item
#     for each item in the list:
#         if item > biggest: biggest = item
#     return biggest

def largest(numbers):
    biggest = numbers[0]
    for n in numbers:
        if n > biggest:
            biggest = n
    return biggest

print(largest([3, 9, 2, 7]))      # 9

# TRACING a loop by hand (dry run). Track the variables on paper:
#   total = 0
#   n=1 -> total=1 ; n=2 -> total=3 ; n=3 -> total=6
total = 0
for n in [1, 2, 3]:
    total += n
print(total)                       # 6

# Edge cases are part of the problem. What should largest([]) do?
# (Right now it crashes — see TODO 3.)


# --- TODO 1 ---
# Write pseudocode (as comments) for: "count how many even numbers are in a list".
# Then implement count_evens(numbers) and test it on [1, 2, 3, 4, 6].

# --- TODO 2 ---
# Dry-run this on paper BEFORE running it, and write down what you expect:
#     x = 5
#     while x > 0:
#         print(x)
#         x -= 2
# Then run it. Did your trace match the output?

# --- TODO 3 ---
# largest([]) crashes on an empty list. Make a safe version largest_safe(numbers)
# that returns None when the list is empty.
