"""
Stage 2 — Mini Project: Number Guessing Game
Run: python3 02_control_flow/02_mini_project_guessing_game.py

Goal:
- Computer picks a random number 1..100.
- User keeps guessing until correct.
- After each guess, print "too high" or "too low".
- At the end, print how many attempts it took.
"""

import random

secret = random.randint(1, 100)

# --- TODO ---
# 1. Use a while loop.
# 2. Inside: ask "Your guess: " and convert to int.
# 3. Compare with `secret`. Print hint or "Correct!".
# 4. Count attempts and print the total when the user wins.
