You are fixing and extending Exercise 2: Lab Equipment Manager.

The workspace contains a Streamlit app for managing lab equipment. It has 3 bugs that need to be fixed, tests to be written, and a new feature to be added.

Use the following workspace structure:

workspace2/
├── data/
│   └── equipment.json          ← equipment data (JSON, 8 items)
├── app.py                      ← buggy Streamlit app
├── helpers.py                  ← helper functions (also buggy)
├── tests/
│   └── test_helpers.py         ← create this
├── requirements.md             ← fill this in
├── requirements.txt            ← Python dependencies
└── README.md                   ← update this

First, read the existing `requirements.md` file and fill in all sections based on the application's purpose.

The equipment data is stored in `data/equipment.json`. It contains 8 lab instruments with these fields:

- id
- name
- room
- status (available, in_use, needs_attention)
- last_used
- next_inspection
- owner
- reservations (list of {user, date})

## Bug Fixes

There are 3 bugs to find and fix:

### Bug 1 — Import crash (app.py line 6)

The app crashes immediately with `ModuleNotFoundError: No module named 'utils'`.
The helper module is called `helpers.py`, not `utils.py`.
Fix the import statement: change `from utils import ...` to `from helpers import ...`.

### Bug 2 — Wrong data file path (app.py line 10)

The app starts but shows "No equipment data found" because `DATA_PATH` points to `data/lab_equip.json`.
The actual file is `data/equipment.json`.
Update `DATA_PATH` to `"data/equipment.json"`.

### Bug 3 — Broken status filter (helpers.py line 39)

The multiselect filter returns nothing when multiple statuses are selected.
The `filter_by_status` function compares `eq.get("status") == statuses`, but `statuses` is a list.
Fix by changing `==` to `in`: `eq.get("status") in statuses`.

## Tests

Create `tests/test_helpers.py` using pytest. Cover at minimum:

- `load_equipment` — loads data correctly, returns empty list for missing file
- `filter_by_status` — filters by single status, filters by multiple statuses, returns all when no filter
- `get_attention_needed` — returns equipment with status "needs_attention" or upcoming inspections
- `add_reservation` — adds a reservation, returns False for invalid equipment ID

## Additional Feature

After fixing all bugs, implement **one** of these features:

### Option 1 — Equipment Search

- Add a text input in the UI for searching equipment by name
- Search should be case-insensitive
- Results should update as the user types

### Option 2 — Equipment Management

- Allow updating equipment status or owner from the UI
- Provide a selectbox to choose equipment and fields to edit
- Persist the change in the application data
- Show a success message after update

### Option 3 — Room Filter

- Add a room selection control in the sidebar
- Allow filtering by one or multiple rooms
- Room filter should work together with the existing status filter

## Documentation

Fill in `requirements.md` with:

- **User** — lab team members who need to track and reserve shared equipment
- **Purpose** — view equipment availability, filter by status, reserve instruments, flag items needing attention
- **Must show** — name, room, status, last used, next inspection, owner, reservations
- **Must not show** — internal equipment IDs
- **Done for now** — bugs fixed, filters working, tests passing, one new feature added

Update `README.md` to explain:

- What the project is
- How to install dependencies (`pip install -r requirements.txt`)
- How to run the app (`streamlit run app.py`)
- How to run the tests (`pytest tests/`)

Important:

- Keep changes minimal and focused on the bugs described.
- Write clear, descriptive test names.
- Do not restructure the app beyond what is needed.
- Make sure all 8 instruments from the data file are displayed after fixes.
- The app must start successfully with `streamlit run app.py`.
- All tests must pass with `pytest tests/`.
