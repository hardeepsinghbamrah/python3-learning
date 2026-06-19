"""
Stage 3 — Mini Project: Contact Book (in-memory)
Run: python3 03_data_structures/02_mini_project_contact_book.py

Goal:
- Menu loop with options:
    1) Add contact (name -> phone)
    2) View all contacts
    3) Search by name
    4) Delete contact
    5) Quit
- Store contacts in a dict: { "Ada": "555-1234", ... }
"""

contacts: dict[str, str] = {}

# --- TODO ---
# Build a while True loop that prints the menu, reads user choice,
# and performs the action. Break the loop on "5".
