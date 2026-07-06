# AI Solution Prompt — Build the Complete Exercise 3 System

You are an expert Python, FastAPI, JavaScript, and SQLite developer.

Build a complete working solution for **Exercise 3 — Live Lab Equipment Dashboard**.

You must follow all requirements in the companion document:

```text
solution_requirements.md
```

Read that document as the authoritative specification. Implement the whole system exactly according to it.

---

## Core Instruction

Create a complete full-stack application that uses:

- FastAPI backend
- HTML/CSS/JavaScript frontend
- SQLite local persistence
- Live API integration with `https://ai-coding.app.empa.ch/lab-equipment`
- Pytest tests

Do **not** use Streamlit.

Do **not** create a mock equipment API as the solution target.

The application must connect to the live lab equipment API through the FastAPI backend.

---

## Required Output

Generate the complete project files using this structure:

```text
workspace3/
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── api_client.py
│   ├── database.py
│   └── models.py
├── static/
│   ├── app.js
│   └── style.css
├── templates/
│   └── index.html
├── tests/
│   ├── test_main.py
│   ├── test_api_client.py
│   └── test_database.py
├── requirements.txt
├── requirements.md
├── README.md
└── task.md
```

All files should be complete and runnable.

---

## Live API

Use this default base URL:

```text
https://ai-coding.app.empa.ch/lab-equipment
```

Make it configurable using:

```bash
LAB_EQUIPMENT_API_URL
```

If the environment variable is not set, use the live URL above.

---

## Backend Requirements

Implement `backend/main.py` with a FastAPI app named `app`.

Required routes:

```http
GET    /
GET    /health
GET    /api/equipment
GET    /api/equipment/{equipment_id}
PATCH  /api/equipment/{equipment_id}
POST   /api/equipment/{equipment_id}/reserve
POST   /api/equipment/{equipment_id}/run
GET    /api/runs/{job_id}
GET    /api/runs/{job_id}/result
GET    /api/history
```

Behavior:

- `GET /` serves `templates/index.html`.
- Static files are served from `static/`.
- `/api/...` routes proxy to the live lab equipment API through `backend/api_client.py`.
- Request bodies are validated with Pydantic models from `backend/models.py`.
- Important actions are stored in SQLite through `backend/database.py`.
- Upstream API errors are handled gracefully.
- `409 Conflict` for unfinished results is preserved and returned clearly.

---

## API Client Requirements

Implement `backend/api_client.py`.

Use either `requests` or `httpx`.

Required functions:

```python
def get_equipment():
    ...

def get_equipment_detail(equipment_id: str):
    ...

def update_equipment(equipment_id: str, payload: dict):
    ...

def reserve_equipment(equipment_id: str, payload: dict):
    ...

def start_run(equipment_id: str, payload: dict):
    ...

def get_run_status(job_id: str):
    ...

def get_run_result(job_id: str):
    ...
```

Use a helper to normalize upstream HTTP errors into exceptions that FastAPI can convert into meaningful responses.

---

## Model Requirements

Implement `backend/models.py`.

Include:

- `EquipmentStatus` enum with `available`, `in_use`, `needs_attention`
- `RunStatus` enum with `queued`, `running`, `completed`, `failed`
- `EquipmentUpdate`
- `ReservationRequest`
- `RunRequest`

Validation rules:

- Reservation user must not be empty.
- Reservation date must not be empty.
- Run duration must be a positive integer.
- Equipment status must be one of the enum values.

Use Pydantic v2-compatible syntax where possible. If compatibility with the installed FastAPI version requires Pydantic v1 style validators, use that instead.

---

## SQLite Requirements

Implement `backend/database.py`.

Use the Python standard library `sqlite3`.

Default database file:

```text
lab_dashboard.db
```

Allow the DB path to be configured using:

```bash
LAB_DASHBOARD_DB
```

Create table:

```sql
CREATE TABLE IF NOT EXISTS activity_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    event_type TEXT NOT NULL,
    equipment_id TEXT,
    job_id TEXT,
    details TEXT
);
```

Required functions:

```python
def init_db():
    ...

def insert_activity(event_type: str, equipment_id: str | None = None, job_id: str | None = None, details: str | None = None):
    ...

def get_recent_activity(limit: int = 20):
    ...
```

Return history records as dictionaries.

Insert events for:

- viewing details
- updating equipment
- creating reservations
- starting runs
- detecting completed runs
- fetching results
- useful API errors

---

## Frontend Requirements

Implement:

```text
templates/index.html
static/app.js
static/style.css
```

Use plain HTML, CSS, and JavaScript.

No frontend build system.

No React.

No Streamlit.

The dashboard must include:

1. Equipment overview
2. Equipment details
3. Reservation form
4. Measurement run form
5. Progress/status section
6. Result table
7. Activity history
8. Error/success messages

---

## JavaScript Requirements

Implement explicit frontend state, for example:

```javascript
const state = {
  equipment: [],
  selectedEquipmentId: null,
  selectedEquipment: null,
  activeJobId: null,
  activeRunStatus: null,
  activeRunProgress: 0,
  measurements: [],
  history: []
};
```

Required behavior:

- On page load, fetch `/api/equipment` and `/api/history`.
- Render equipment cards dynamically.
- Clicking a card or button loads `/api/equipment/{id}`.
- Reservation form posts to `/api/equipment/{id}/reserve`.
- Run form posts to `/api/equipment/{id}/run`.
- After starting a run, poll `/api/runs/{job_id}` every second.
- Stop polling when status is `completed` or `failed`.
- When completed, fetch `/api/runs/{job_id}/result`.
- If result returns `409`, show a friendly waiting message.
- Render measurements in a table.
- Refresh activity history after important actions.

---

## Styling Requirements

Create a clean, readable dashboard.

Include:

- Equipment cards
- Status badges
- Forms with labels
- Buttons with hover states
- Progress bar
- Success and error messages
- Responsive layout

Keep styling simple and maintainable.

---

## Tests Required

Implement pytest tests.

Tests should not depend on the live API being reachable. Mock external calls where needed.

Create at least:

### `tests/test_main.py`

Test:

- `GET /health`
- validation rejects invalid reservation payload
- validation rejects invalid run duration
- history endpoint returns data when database is initialized

### `tests/test_api_client.py`

Test:

- API client builds/calls the correct endpoint for equipment list
- API client calls correct detail endpoint
- API client preserves or exposes 409 conflict behavior for results

Use monkeypatch or mocking.

### `tests/test_database.py`

Test:

- database initializes successfully
- activity can be inserted
- recent activity can be retrieved

Use a temporary database path for tests.

---

## Requirements File

Create `requirements.txt` with at least:

```text
fastapi
uvicorn
requests
pydantic
jinja2
pytest
httpx
```

If you only use `requests` for runtime, still include `httpx` if needed by FastAPI TestClient.

Do not include Streamlit.

---

## README Requirements

Create `README.md` with:

- Project description
- Architecture
- Live API base URL
- Setup instructions
- Run instructions
- Route list
- SQLite explanation
- Testing instructions
- Known limitations

Run command:

```bash
uvicorn backend.main:app --reload --port 8000
```

Open:

```text
http://localhost:8000
```

---

## Quality Expectations

The generated solution should be:

- Complete
- Runnable
- Clear
- Beginner-friendly
- Well-structured
- Tested
- Robust against common API errors

Avoid unnecessary complexity.

Prefer straightforward code that students can read and understand.

---

## Final Response Format

When you finish generating the solution, provide:

1. A short summary of what was created.
2. The file tree.
3. Setup and run commands.
4. Test command.
5. A note that the live API URL can be configured with `LAB_EQUIPMENT_API_URL`.

Do not omit any required files.
