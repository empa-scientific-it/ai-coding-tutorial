# Exercise 3 — API + Collaboration

> **Scenario:** Other teams want to reuse your simulation. Split it into a FastAPI backend and connect your Streamlit app to it.

## Your Tasks

1. Create `backend/main.py` — a FastAPI server with `/health` and `/simulate` endpoints
2. Add a Pydantic model to validate the `/simulate` request body
3. Update `app.py` to call the backend via HTTP (use `BACKEND_URL` env var)
4. Document the API in this README

## Running Both Services

```bash
pip install fastapi uvicorn requests streamlit pydantic

# Terminal 1 — backend
uvicorn backend.main:app --port 8000 --reload

# Terminal 2 — frontend
BACKEND_URL=http://localhost:8000 streamlit run app.py
```

## Sample Request (test the API directly)

```bash
curl -X POST http://localhost:8000/simulate \
  -H 'Content-Type: application/json' \
  -d '{"data": [[100, 200], [110, 210]], "steps": 5}'
```

## Progress Dashboard

Open **http://localhost:10000** to track your progress.

## Your Task

Build a data simulation app. Read the full task at [../exercise3/task.md](../exercise3/task.md).

## Files to create

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit application |
| `requirements.md` | What your app does (describe CSV input, simulation, plot output) |
| `README.md` | How to install and run your app |
| `tests/test_simulation.py` | Tests for your simulation function |

## Running your app

```bash
pip install -r requirements.txt
streamlit run app.py
```
