# Exercise 4 — Production Ready

> **Scenario:** This will be used company-wide. It must not crash, handle malicious input safely, and have a deployment story.

## Your Tasks

1. Add input validation: file size cap, max rows, bad column types
2. Wrap risky operations in `try/except` with user-friendly messages
3. Write edge case tests in `tests/test_edge_cases.py`
4. Create a `Dockerfile` that builds and runs the app
5. Write `deployment.md` with local + Docker run instructions
6. Add `.github/workflows/ci.yml` to run tests on every push

## Running the App

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Running Tests

```bash
pytest tests/ -v
```

## Building with Docker

```bash
docker build -t data-explorer .
docker run -p 8501:8501 data-explorer
```

## Progress Dashboard

Open **http://localhost:10000** to track your progress.

## Your Task

Build a full data dashboard app. Read the full task at [../exercise4/task.md](../exercise4/task.md).

## Files to create

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit application |
| `requirements.md` | What your app does |
| `README.md` | How to install and run your app |
| `tests/` | Tests for your app |

## Running your app

```bash
pip install -r requirements.txt
streamlit run app.py
```
