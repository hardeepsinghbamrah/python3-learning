"""
Stage 9 — Intermediate Python
Run: python3 09_intermediate/01_decorators_generators.py
"""

import time
from functools import wraps

# --- Decorator: a function that wraps another function ---
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@timer
def slow_sum(n: int) -> int:
    return sum(range(n))

slow_sum(1_000_000)


# --- Generator: produces values lazily with `yield` ---
def fibonacci(limit: int):
    a, b = 0, 1
    while a < limit:
        yield a
        a, b = b, a + b

print(list(fibonacci(50)))


# --- Dataclass: less boilerplate for data-holder classes ---
from dataclasses import dataclass

@dataclass
class Point:
    x: float
    y: float

p = Point(1.0, 2.0)
print(p)            # auto __repr__: Point(x=1.0, y=2.0)


# --- TODO 1 ---
# Write a decorator @log_calls that prints "calling <name> with args=..., kwargs=..."
# every time the wrapped function is called.

# --- TODO 2 ---
# Write a generator read_lines(path) that yields one line at a time from a file
# (so it works on huge files without loading them all into memory).

# --- TODO 3 ---
# Convert your Stage 6 Account class into a @dataclass.
