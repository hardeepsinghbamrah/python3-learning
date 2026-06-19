"""
Stage 15 — pandas DataFrames (a table data structure)
Run: python3 15_numpy_pandas/02_pandas_dataframes.py
Requires: pip install pandas

Topics:
- pandas builds two data structures on top of NumPy arrays:
    Series    - a labelled 1-D column (an array + an index).
    DataFrame - a table: many Series sharing one index (think a spreadsheet / SQL table).
- This is the data structure you use for real-world tabular data (CSV, Excel, SQL).
- Core skills: create/inspect, select columns & rows, filter by condition, sort,
  add columns, and group-and-aggregate (groupby) — the table version of a hash map.
- Reading a file: pd.read_csv("file.csv"). Here we build the data inline so the
  example runs with no external file.
"""

import pandas as pd

# --- Examples ---

# Build a DataFrame from a dict (each key is a column)
df = pd.DataFrame({
    "name":  ["Ada", "Bob", "Cal", "Dee"],
    "dept":  ["CS", "EE", "CS", "EE"],
    "score": [88, 72, 95, 60],
})
print(df)
print(df.shape)                    # (4, 3)  -> rows, columns

# Inspect
print(df.columns.tolist())         # ['name', 'dept', 'score']
print(df["score"].mean())          # 78.75
print(df.head(2))                  # first 2 rows

# Select a column (a Series) and multiple columns (a DataFrame)
print(df["name"])                  # one Series
print(df[["name", "score"]])       # two columns

# Filter rows by condition (boolean masking, like NumPy)
top = df[df["score"] >= 80]
print(top)                         # only Ada and Cal

# Sort
print(df.sort_values("score", ascending=False))

# Add a derived column
df["passed"] = df["score"] >= 70
print(df)

# GROUP BY — split rows into groups and aggregate each (a hash-map over a key column)
print(df.groupby("dept")["score"].mean())   # average score per department


# --- TODO 1 ---
# Add a column "grade": "A" if score >= 90, "B" if >= 75, else "C".
# Hint: look up pd.cut, or write a function and use df["score"].apply(...).

# --- TODO 2 ---
# Print only the names of students in the "CS" department who passed (score >= 70).

# --- TODO 3 ---
# Use groupby to print how MANY students are in each department (.count() or .size()).

# --- TODO 4 ---
# Save df to "students.csv" with df.to_csv(..., index=False), then read it back with
# pd.read_csv and confirm it matches. (This file is fine to delete afterwards.)
