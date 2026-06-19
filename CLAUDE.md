# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A self-paced Python learning curriculum, **not** an application. It is a set of standalone
exercise scripts organized into 10 progressive stages (`01_basics/` → `10_projects/`). The
human is learning by doing: each file teaches a topic and leaves `TODO` blocks for them to
complete by hand.

## Critical: don't solve the exercises unless explicitly asked

Most `.py` files contain `# --- TODO N ---` comments that are intentionally left blank for the
learner to fill in. **Do not complete, fill in, or "fix" these TODOs unprompted.** If asked to
help with an exercise, prefer explaining the concept or giving hints over writing the full
solution. Only write the answer when the user clearly asks for it.

## Two parallel formats

Each exercise exists in two forms with the same basename:

- **`.ipynb` notebooks** (the primary learning surface): each stage is split into `## Topic`
  sections — notes (markdown) → a runnable worked example (code) → a `### 📝 Assignment`
  markdown cell → an empty code cell for the student. Every topic has exactly one assignment;
  mini-project notebooks have a single project assignment.
- **`.py` scripts** (the originals): a module docstring with the stage name + `Run:` line +
  `Topics:` notes, worked `# --- Examples ---`, then `# --- TODO ---` blocks.

Keep the two in sync if you change one. The notebooks are generated from a script in the
session scratchpad — regenerating it overwrites all `.ipynb` files, so hand-edits to notebooks
won't survive a regen. Mini-projects (`NN_mini_project_*.py` / `.ipynb`) combine a stage's
concepts into one program.

## Running and tooling

```bash
# Run any single exercise from the repo root (paths in docstrings assume repo root):
python3 01_basics/01_variables_and_types.py

# Run the notebooks:
python3 -m venv .venv && source .venv/bin/activate
pip install -r 08_libraries/requirements.txt   # requests, rich, pytest, jupyterlab
jupyter lab     # then open any NN_*/*.ipynb

# Tests / linting are introduced as learning topics (Stage 7 & 10), not yet present in the repo:
pytest          # once tests exist
ruff check .    # style checks
```

Requires Python 3.11+ (the code uses `list[dict]`-style built-in generics).

## Notes

- No git repository is initialized here yet.
- Mini-projects that persist data (e.g. `05_modules_files_errors/expenses.json`,
  `data.json`) write next to their script via `Path(__file__).parent`; these data files are
  gitignored.
