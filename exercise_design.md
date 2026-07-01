# Curriculum: Exercises 1, 2 & 3

## Structure Principle (applies to all exercises)

Learners always produce the same core artifacts (your supervisor checks them):

* `requirements.md`
* `README.md`
* working code (HTML or Python app)

This creates repeatable habits.

***

# 🧪 Exercise 1 — Static HTML: "Lab Equipment Dashboard"

## 🎯 Theme

**Requirements gathering + HTML/CSS basics** (first contact with building a UI).

## 🧩 Scenario

> "We need a small website for lab equipment so people can see what is available and what needs attention. Use the data in the data folder."

## ✅ Starting state

The learner receives:

* `data/lab_equipment.md` — a markdown table with 8 equipment entries and 11 columns
* `requirements.md` — an empty template with structured questions

The key insight: **not all 11 columns belong on the page**. Some are essential (name, room, status), some are confusing or irrelevant (config_specs, parts), some are debatable (notes, maintainer). The learner must fill out `requirements.md` to make these decisions before coding.

## ✅ Tasks

From the provided data, they create:

* `requirements.md` (filled out — who, purpose, must show, must not show)
* `index.html` (equipment data as an HTML table, filtered columns)
* `style.css` (readable styling, status color coding)
* `README.md` (how to open the page)

## 🧠 Terminology taught

* HTML, tags, elements, attributes
* CSS, selectors, properties
* Table, row, cell
* Requirements, audience, data curation
* README, documentation

## 🧪 System-testable milestones

* `requirements.md` exists and has content under User, Must show, Must not show
* `index.html` exists, contains `<table>`, contains equipment names ("Climate Chamber")
* `style.css` exists and is linked from `index.html`
* `index.html` contains status values (available, needs_attention)
* `index.html` does NOT contain `config_specs` (learner should have filtered this out)
* `README.md` exists and mentions `index.html`

> **Goal:** "I can gather requirements, decide what matters, and build a simple page from raw data."

***

# 🧪 Exercise 2 — Fix the Bugs: "Lab Equipment Manager"

## 🎯 Theme

**Debugging, reading errors, using a framework** — introduction to Streamlit through fixing broken code.

## 🧩 Scenario

> "A colleague quickly built a Streamlit app for managing lab equipment. It has 3 bugs. Fix them, make the tests pass, and document your work."

## ✅ Starting state

The learner receives a broken Streamlit app with:

* `app.py` — the main app (3 bugs)
* `helpers.py` — utility functions (contains one of the bugs)
* `data/equipment.json` — equipment data in JSON format
* `tests/test_equipment.py` — some tests currently fail
* `requirements.md` — empty template
* `requirements.txt` — Python dependencies

### The 3 Bugs (graduated difficulty)

1. **🔴 Import crash** — `app.py` does `from utils import ...` but the file is called `helpers.py`. Running `streamlit run app.py` immediately crashes with `ModuleNotFoundError`. Teaches: reading stack traces.

2. **🟡 Silent data failure** — `app.py` sets `DATA_PATH = "data/lab_equipment.json"` but the file is actually `data/equipment.json`. The app starts fine but shows "No equipment data found." — no error. Teaches: debugging silent failures.

3. **🟠 Logic error** — `filter_by_status()` in `helpers.py` uses `== statuses` instead of `in statuses`. Works fine with a single status, breaks with multiselect. Teaches: reading and understanding code logic.

## ✅ Tasks

Learners must:

* Fix Bug 1 (crash) — get the app to start
* Fix Bug 2 (silent) — get the data to show up
* Fix Bug 3 (logic) — make the filter work for multiple statuses
* Run `pytest tests/` and make all tests pass
* Fill out `requirements.md`
* Write `README.md`

## 🧠 Terminology taught

* Streamlit, framework, interactive app
* Stack trace, ModuleNotFoundError
* Silent failure, debugging
* JSON, data loading
* pytest, tests, assertions
* Bug, logic error, comparison operators

## 🧪 System-testable milestones

* `requirements.md` exists with User and Must show sections
* `app.py` imports from `helpers` (not `utils`)
* `app.py` references `equipment.json` (not `lab_equipment.json`)
* `helpers.py` uses `in statuses` (not `== statuses`)
* `pytest workspace2/tests` passes
* `README.md` exists with `streamlit run app.py`

> **Goal:** "I can read error messages, debug silent failures, fix logic bugs, and run tests."

***

# 🧪 Exercise 3 — API Integration: "Live Lab Equipment Dashboard"

## 🎯 Theme

**API discovery, HTTP client consumption, polling asynchronous state, data plotting** — integrating with live backend APIs.

## 🧩 Scenario

> "A central lab equipment service exists. Your team needs an internal dashboard. Your task is to discover the API docs, build a Python client module to wrap the endpoints, make sure all tests pass, and implement a live dashboard that polls for measurement runs."

## ✅ Starting state

The learner receives:

* `api_server.py` — a mock FastAPI equipment server running on port 8003
* `tests/test_client.py` — client test suite (all skipped/failing initially)
* `requirements.md` — empty template
* `requirements.txt` — Python dependencies

## ✅ Tasks

Learners must:

* Start the mock API and explore the OpenAPI/Swagger docs
* Document endpoints in `API_CONTRACT.md`
* Create `equipment_client.py` using `requests` to consume the API (list, detail, reserve, run, poll)
* Run `pytest tests/` and make all client tests pass
* Create `app.py` — a Streamlit dashboard that connects to `equipment_client.py` and supports reservations, measurement runs, live status polling, and plotting measurement data.
* Fill out `requirements.md` and write `README.md`

## 🧠 Terminology taught

* OpenAPI / Swagger, endpoints
* REST API, JSON payloads
* HTTP Client, requests library (GET, POST, PATCH)
* Polling, asynchronous job states (queued -> running -> completed)
* API Contract, schema documentation

## 🧪 System-testable milestones

* `requirements.md` exists with User, Must show sections
* `API_CONTRACT.md` exists and documents `/equipment` and `/runs` endpoints
* `equipment_client.py` exists and defines client functions (`list_equipment`, `get_equipment`, `reserve_equipment`, `start_run`, `get_run_status`, `get_run_result`)
* `equipment_client.py` imports `requests` and calls `requests.get`
* `app.py` imports `streamlit` and `equipment_client`, calls `list_equipment`
* `app.py` and `equipment_client.py` implement reservation (`reserve`)
* `pytest workspace3/tests` passes (when the mock API is running on port 8003)
* `README.md` exists and mentions `api_server` and `streamlit run app.py`

> **Goal:** "I can discover unfamiliar APIs, build a reliable client module, run integration tests, and build an app that coordinates asynchronous polling."

***

# Terminology Split

## Exercise 1 (HTML + Requirements)

* HTML, CSS, tags, elements
* Table, rows, columns
* Requirements, audience, data curation
* README, documentation basics

## Exercise 2 (Debugging + Streamlit)

* Streamlit, framework, interactive UI
* Stack trace, exceptions, ModuleNotFoundError
* Silent failure, debugging strategy
* JSON, data format, file paths
* pytest, assertions, test-driven fixing

## Exercise 3 (API Client + Polling)

* OpenAPI / Swagger, REST API endpoints
* requests library, HTTP GET / POST / PATCH
* Polling, async jobs (queued/running/completed)
* API contract, schema documentation

***

# Practical Implementation Tip (for your supervisor)

To keep everything testable and consistent, define:

* **exercise-level "contracts"** (required files, required code patterns)
* a `rubric.yaml` per exercise
* checks that validate each step independently

***
