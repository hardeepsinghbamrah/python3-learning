"""
Stage 1 — Python Basics
Run: python3 01_basics/01_variables_and_types.py

Topics:
- Variables hold data. Python figures out the type automatically.
- Common types: int, float, str, bool
"""

# --- Examples ---
name = "Ada"          # str
age = 30              # int
height_m = 1.65       # float
is_learning = True    # bool

print(name, age, height_m, is_learning)
print(type(name), type(age), type(height_m), type(is_learning))

# f-strings (preferred way to format text)
print(f"{name} is {age} years old and {height_m}m tall.")


# --- TODO 1 ---
# Create variables for your: first_name, last_name, birth_year (int).
# Print them in one line using an f-string.


# --- TODO 2 ---
# Calculate your age from birth_year. Hint: use 2026 as current year for now.
# Print: "<first_name> is <age> years old."


# --- TODO 3 ---
# Ask the user their name with input() and greet them.
# Note: input() always returns a string. Use int(input(...)) if you need a number.
