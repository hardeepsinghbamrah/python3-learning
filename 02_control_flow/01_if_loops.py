"""
Stage 2 — Control Flow
Run: python3 02_control_flow/01_if_loops.py
"""

# if / elif / else
score = 72
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "F"
print(f"Score {score} -> Grade {grade}")

# for loop
for i in range(5):           # 0,1,2,3,4
    print("i =", i)

# while loop
n = 3
while n > 0:
    print("countdown:", n)
    n -= 1

# break & continue
for x in range(10):
    if x == 3:
        continue   # skip 3
    if x == 7:
        break      # stop at 7
    print("x =", x)


# --- TODO 1 ---
# Print only even numbers from 1 to 20 using a for loop.

# --- TODO 2 ---
# Ask the user for a number. Print whether it's positive, negative, or zero.

# --- TODO 3 ---
# Print the multiplication table of 7 (7 x 1 = 7, ..., 7 x 10 = 70).
