"""
Stage 5 — Modules, Files & Errors
Run: python3 05_modules_files_errors/01_files_and_json.py
"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data.json"

# --- Write JSON ---
users = [
    {"name": "Ada", "age": 30},
    {"name": "Linus", "age": 50},
]
DATA_FILE.write_text(json.dumps(users, indent=2))
print(f"Wrote {DATA_FILE}")

# --- Read JSON ---
loaded = json.loads(DATA_FILE.read_text())
print("Loaded:", loaded)

# --- try / except ---
try:
    value = int("not a number")
except ValueError as e:
    print(f"Caught error: {e}")
finally:
    print("This always runs.")


# --- TODO 1 ---
# Append a new user {"name": "Grace", "age": 40} to the JSON file.
# Steps: read -> modify list -> write back.

# --- TODO 2 ---
# Write a function safe_divide(a, b) that catches ZeroDivisionError
# and returns None instead of crashing.

# --- TODO 3 ---
# Create a text file "notes.txt" with 3 lines, then read and print each line.
