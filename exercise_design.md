***

# Curriculum: Exercises 1 & 2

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

***

# Practical Implementation Tip (for your supervisor)

To keep everything testable and consistent, define:

* **exercise-level "contracts"** (required files, required code patterns)
* a `rubric.yaml` per exercise
* checks that validate each bug fix independently

***
