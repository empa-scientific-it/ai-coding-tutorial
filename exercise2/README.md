# Exercise 2 — Refactor & Fix Bugs

> **Scenario:** A teammate made v0.1 fast. It's fragile and messy. Make it maintainable without breaking the hidden debug feature.

## Your Starting Point

`app.py` in this folder is the messy starter. It works (mostly) but has two bugs, duplicate code, and no tests.

## Your Tasks

1. **Find and fix 2 bugs** — the failing tests in `tests/test_bugs.py` will guide you
2. **Refactor** the functions into modules:
   - `src/io.py` → `load_images(folder)`
   - `src/simulation.py` → `run_simulation(df, steps)`
   - `src/plots.py` → `make_plot(data, title)`
3. **Update `app.py`** to import from `src/`
4. **Keep the debug feature** — `?debug=1` in the URL must still work
5. **Write docs** — `architecture.md` and `how_to_modify.md`

## Running the App

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Running Tests

```bash
pytest tests/ -v
```

Tests are **currently failing** — that's expected. Fix the bugs and refactor to make them pass.

## Hints

- Open `tests/test_bugs.py` to see exactly what each test expects
- Look for `# BUG` comments in `app.py`
- The debug feature is marked `# HIDDEN FEATURE` — don't remove it!

## Sample Data

Use `data/sample.csv` to test the app.

## Your Task

Build a CSV data loader and explorer app. Read the full task at [../exercise2/task.md](../exercise2/task.md).

## Files to create

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit application |
| `requirements.md` | What your app does |
| `README.md` | How to install and run your app |

## Running your app

```bash
pip install -r requirements.txt
streamlit run app.py
```
