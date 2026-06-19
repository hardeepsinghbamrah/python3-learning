# Python Learning Roadmap — Programming for Problem Solving & Data Structures

A hands-on, step-by-step path to learn Python from scratch, aligned to a first-year
**Programming for Problem Solving (PPS)** + **Data Structures** course. Each stage has a
folder with small exercises. **Goal: write code every day, don't just read.**

The roadmap is in two parts:

- **Part 1 — Programming for Problem Solving (Stages 1–10):** Python language fundamentals,
  control flow, functions, files, and OOP — the tools you solve problems *with*.
- **Part 2 — Data Structures & Algorithms (Stages 11–15):** the problem-solving method,
  recursion, complexity (Big-O), searching/sorting, the classic data structures
  (stacks, queues, linked lists, hash tables, trees, graphs), and the library data
  structures (NumPy arrays, pandas DataFrames).

> Tip: you don't have to finish all of Part 1 before starting Part 2. Once you've done
> Stages 1–6 (through OOP), you have enough Python to begin Stage 11.

---

## How to use this repo

1. Work through stages in order (01 → 10).
2. For each topic: read the short notes at the top of the file, then **complete the TODOs** in the same file.
3. Run a file from the terminal: `python3 path/to/file.py`
4. Don't skip the mini-projects — they cement concepts.

---

## Prerequisites (Day 0)

- Install Python 3.11+ → check with `python3 --version`
- Install VS Code + the **Python** extension (already in this workspace).
- Learn 5 terminal commands: `cd`, `ls`, `pwd`, `mkdir`, `python3`.
- Create your first virtual environment:
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

---

## Stage 1 — Python Basics (Week 1)
Folder: `01_basics/`

- Variables, data types (int, float, str, bool)
- Operators (arithmetic, comparison, logical)
- `input()` and `print()` with f-strings
- Type conversion (`int()`, `str()`, `float()`)
- Comments and code style (PEP 8 basics)

**Mini-project:** Tip calculator.

---

## Stage 2 — Control Flow (Week 1–2)
Folder: `02_control_flow/`

- `if` / `elif` / `else`
- `for` loops, `while` loops
- `break`, `continue`, `pass`
- `range()` and iterating over strings/lists
- Nested loops

**Mini-project:** Number guessing game.

---

## Stage 3 — Data Structures (Week 2–3)
Folder: `03_data_structures/`

- **List**: indexing, slicing, methods (`append`, `pop`, `sort`)
- **Tuple**: immutability, unpacking
- **Dict**: keys/values, iteration, `.get()`
- **Set**: uniqueness, set operations
- List/dict comprehensions
- String methods (`split`, `join`, `strip`, `replace`)

**Mini-project:** Contact book stored as a dict.

---

## Stage 4 — Functions (Week 3)
Folder: `04_functions/`

- Defining functions, parameters, return values
- Default args, keyword args, `*args`, `**kwargs`
- Scope (local vs global)
- Lambda functions
- `map`, `filter` (briefly)
- Docstrings & type hints (`def add(a: int, b: int) -> int:`)

**Mini-project:** Unit converter (length, weight, temperature).

---

## Stage 5 — Modules, Files & Errors (Week 4)
Folder: `05_modules_files_errors/`

- Importing modules (`math`, `random`, `datetime`, `os`, `pathlib`)
- Writing your own module and importing it
- Reading/writing text files (`with open(...) as f:`)
- Reading/writing JSON and CSV
- `try` / `except` / `finally`, raising exceptions

**Mini-project:** Expense tracker that saves to a JSON file.

---

## Stage 6 — Object-Oriented Programming (Week 5)
Folder: `06_oop/`

- Classes and objects, `__init__`, `self`
- Instance vs class attributes
- Methods, `@classmethod`, `@staticmethod`
- Inheritance and `super()`
- `__str__`, `__repr__`, basic dunder methods
- Encapsulation (`_private`, properties)

**Mini-project:** Bank account system with `Account` and `SavingsAccount`.

---

## Stage 7 — Standard Library & Tooling (Week 6)
Folder: `07_stdlib_and_tooling/`

- `collections` (`Counter`, `defaultdict`, `namedtuple`)
- `itertools` basics
- `pathlib` for file paths
- `argparse` for CLI tools
- `logging` instead of `print` for real apps
- Virtual environments + `pip install` + `requirements.txt`
- Formatter/linter: `ruff` or `black`

**Mini-project:** CLI tool that scans a folder and reports file stats.

---

## Stage 8 — Useful Third-Party Libraries (Week 7)
Folder: `08_libraries/`

Pick based on your interest, but try at least two:

- **requests** — call public APIs (e.g., GitHub, weather)
- **rich** — pretty terminal output
- **pandas** — tabular data (CSV/Excel analysis)
- **beautifulsoup4** — simple web scraping
- **pytest** — write your first tests

**Mini-project:** Fetch weather for a city and pretty-print a forecast table.

---

## Stage 9 — Intermediate Python (Week 8)
Folder: `09_intermediate/`

- List/dict/set comprehensions (deep dive)
- Generators and `yield`
- Decorators
- Context managers (`with` and writing your own)
- Iterators vs iterables
- `dataclasses`
- Type hints in depth (`list[int]`, `Optional`, `Union`)

**Mini-project:** Build a `@timer` decorator and use it on real functions.

---

## Stage 10 — Pick a Track & Build (Week 9+)
Folder: `10_projects/`

Choose **one track** and build 2–3 real projects:

| Track | Tools | Project ideas |
|---|---|---|
| **DSA / Problem Solving** | stdlib only | Maze solver (BFS), expression evaluator (stacks), mini spell-checker (hashing) |
| Web Backend | FastAPI / Flask | Todo API, URL shortener |
| Data / Analytics | pandas, matplotlib | Analyze a public dataset, build a dashboard |
| Automation | os, requests, schedule | Auto-rename files, scrape & email reports |
| Testing / Quality | pytest, ruff, mypy | Add tests + CI to one of your earlier projects |

> For your course, the **DSA / Problem Solving** track is the most relevant — it reuses the
> data structures from Stages 11–14.

---

# Part 2 — Data Structures & Algorithms

## Stage 11 — Problem Solving & Recursion
Folder: `11_problem_solving/`

- A repeatable method: understand → examples → plan (pseudocode) → code → test
- Pseudocode, flowcharts, and tracing/dry-running code by hand
- What an algorithm is; edge cases
- Recursion: base case vs recursive case, the call stack
- Classic recursion: factorial, sum, Fibonacci, GCD, Towers of Hanoi

**Practice:** power, GCD, recursive string reversal.

---

## Stage 12 — Complexity, Searching & Sorting
Folder: `12_searching_sorting/`

- Algorithm complexity with **Big-O**: O(1), O(log n), O(n), O(n log n), O(n²)
- Worst case, dropping constants, time vs space complexity
- **Searching:** linear search (O(n)), binary search (O(log n), needs a sorted list)
- **Sorting:** bubble, selection, insertion, merge, quick — by hand, then compare to `sorted()`

**Practice:** count comparisons/swaps to *see* the complexity differences.

---

## Stage 13 — Linear Data Structures
Folder: `13_linear_structures/`

- **Stack** (LIFO): push/pop/peek; balanced brackets, undo, palindromes
- **Queue** (FIFO) with `collections.deque`; why `list.pop(0)` is O(n); circular queue, deque
- **Linked list** (nodes + references): singly & doubly; insert/delete/traverse/reverse
- Trade-offs vs Python's built-in `list`

**Practice:** reverse a list with a stack, delete from a linked list, build a circular queue.

---

## Stage 14 — Non-linear Data Structures
Folder: `14_nonlinear_structures/`

- **Hashing & hash tables:** hash functions, collisions (chaining), load factor; why `dict`/`set` are fast
- **Trees & BSTs:** root/parent/child/leaf/height; in-/pre-/post-order traversals; search & insert
- **Graphs:** adjacency lists; **BFS** (queue, shortest path) and **DFS** (stack/recursion)

**Practice:** tree height & leaf count, shortest path with BFS, iterative DFS.

---

## Stage 15 — NumPy & pandas (library data structures)
Folder: `15_numpy_pandas/`  ·  `pip install numpy pandas`

After building data structures by hand, meet the production-grade ones:

- **NumPy `ndarray`** — a contiguous, single-type array: vectorized math, slicing,
  shapes/axes, built-in sort/search, boolean masking. Why it beats a list of numbers.
- **pandas `Series` / `DataFrame`** — the table data structure for real data (CSV/Excel/SQL):
  select, filter, sort, add columns, and `groupby` (a hash-map over a key column).

**Practice:** vectorized temperature conversion, list-vs-NumPy timing, filter + groupby on a table.

---

## Setup — install everything at once

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt    # numpy, pandas, jupyterlab, requests, rich, pytest
```

---

## Daily habit (the only rule that matters)

- 30–60 minutes of coding per day > 4 hours on weekends.
- After each stage, **rewrite the mini-project from scratch without looking**.
- Push your code to GitHub from Stage 5 onward.

Happy coding!
