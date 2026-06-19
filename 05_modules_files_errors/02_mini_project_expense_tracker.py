"""
Stage 5 — Mini Project: Expense Tracker (JSON-backed)
Run: python3 05_modules_files_errors/02_mini_project_expense_tracker.py

Goal:
- Menu: 1) Add expense  2) List expenses  3) Show total  4) Quit
- Each expense: {"date": "2026-06-18", "category": "food", "amount": 12.5}
- Persist to expenses.json so data survives restarts.
"""

import json
from datetime import date
from pathlib import Path

STORE = Path(__file__).parent / "expenses.json"

def load() -> list[dict]:
    if not STORE.exists():
        return []
    return json.loads(STORE.read_text())

def save(items: list[dict]) -> None:
    STORE.write_text(json.dumps(items, indent=2))

# --- TODO ---
# Build the menu loop. Use load() at start and save() after every change.
# For "Add", ask for category and amount; auto-fill date with str(date.today()).
