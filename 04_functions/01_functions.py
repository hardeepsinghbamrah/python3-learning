"""
Stage 4 — Functions
Run: python3 04_functions/01_functions.py
"""

# Basic function with type hints and docstring
def add(a: int, b: int) -> int:
    """Return the sum of a and b."""
    return a + b

print(add(2, 3))

# Default arguments
def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"

print(greet("Ada"))
print(greet("Ada", greeting="Hi"))

# *args and **kwargs
def summarize(*numbers, **options):
    total = sum(numbers)
    if options.get("squared"):
        total = total ** 2
    return total

print(summarize(1, 2, 3))
print(summarize(1, 2, 3, squared=True))

# Lambda — small anonymous function
double = lambda x: x * 2
print(double(5))


# --- TODO 1 ---
# Write is_even(n: int) -> bool that returns True if n is even.

# --- TODO 2 ---
# Write max_of_three(a, b, c) without using built-in max().

# --- TODO 3 ---
# Write a function word_count(text: str) -> dict[str, int]
# that returns how many times each word appears.
