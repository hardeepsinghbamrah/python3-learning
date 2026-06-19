# Stage 10 — Pick a Track & Build Real Projects

By this point you know enough Python to be dangerous. Stop doing tutorials. Start building.

## Rules
1. Pick **one** track below.
2. Build the project end-to-end. Push it to GitHub.
3. Write a README explaining what it does and how to run it.
4. After project #1, repeat with a harder idea.

---

## Track A — Web Backend (FastAPI)

```bash
pip install fastapi uvicorn
```

**Project: Todo API**
- `GET /todos`, `POST /todos`, `PATCH /todos/{id}`, `DELETE /todos/{id}`
- Store in a JSON file first, then upgrade to SQLite with `sqlite3`.

---

## Track B — Data Analysis

```bash
pip install pandas matplotlib jupyter
```

**Project: Analyze a public CSV**
- Download a dataset from https://www.kaggle.com/datasets or https://data.gov
- Load with `pandas.read_csv`
- Answer 3 questions about the data
- Plot 1 chart with `matplotlib`

---

## Track C — Automation

**Project: File organizer**
- Script that scans `~/Downloads` and moves files into subfolders by extension
  (e.g., `Images/`, `PDFs/`, `Archives/`).
- Bonus: schedule it with `cron` (macOS/Linux).

---

## Track D — Testing & Quality

```bash
pip install pytest ruff mypy
```

**Project: Add tests to one of your earlier mini-projects**
- Write at least 10 unit tests with `pytest`.
- Fix any bugs you find.
- Add `ruff check .` to catch style issues.

---

## When you finish a project

- Write down 3 things you learned.
- Pick the next, slightly harder project.
- Don't go back to passive tutorials.
