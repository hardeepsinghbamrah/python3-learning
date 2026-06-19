"""
Stage 7 — Standard Library & Tooling
Run: python3 07_stdlib_and_tooling/01_stdlib_tour.py
"""

from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

# Counter — count things fast
words = "the quick brown fox jumps over the lazy dog the".split()
print(Counter(words))                       # Counter({'the': 3, ...})

# defaultdict — auto-create missing keys
groups: dict[str, list[str]] = defaultdict(list)
for name in ["Ada", "Alan", "Bob", "Brian"]:
    groups[name[0]].append(name)
print(dict(groups))

# itertools — combinations of a list
for pair in combinations(["A", "B", "C"], 2):
    print(pair)

# pathlib — modern file paths
here = Path(__file__).parent
print("Files in this folder:")
for p in here.iterdir():
    print(" -", p.name)


# --- TODO 1 ---
# Use Counter to find the 3 most common characters in "mississippi".
# Hint: Counter("mississippi").most_common(3)

# --- TODO 2 (Mini-project: Folder Scanner CLI) ---
# Use argparse to accept a folder path.
# Print: total files, total size in KB, and count by extension.
# Run example:  python3 02_folder_scanner.py /some/folder
