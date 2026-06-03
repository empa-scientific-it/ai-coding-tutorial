***

# Curriculum: Exercises 0 → 4

## Structure Principle (applies to all exercises)

Learners always produce the same core artifacts (your supervisor checks them):

* `requirements.md`
* `README.md`
* `architecture.md` (from Ex2 onwards, light in Ex1)
* `how_to_modify.md` (from Ex2 onwards)
* working app code (`app.py`, `src/…`)
* tests (`tests/…`, from Ex2 onwards)
* `deployment.md` (from Ex4 onwards)

This creates repeatable habits.

***

# 🧪 Exercise 0 — Setup & Vibecoding Fundamentals (No “real app” yet)

## 🎯 Theme

**Tooling + Prompting + Running software** in multiple ways.

## 🧩 Scenario (feels real)

> “You joined a team. You need to get productive today: clone repo, run services, debug setup issues, and use AI tools effectively.”

## ✅ Tasks (hands-on, but safe)

Learners must:

1. **Run the platform** using at least two methods:
   * `docker compose up`
   * and one of:
     * `npm run dev`
     * direct python (`uvicorn …` / `streamlit run …`) depending on your design

2. Create `workspace/setup_notes.md` that includes:
   * what commands they ran
   * what worked / what failed
   * how they fixed it
   * their IDE setup (VS Code/PyCharm) + extensions

3. Complete a small “prompting lab”:
   * write 3 prompts and outcomes in `workspace/prompting.md`
   * e.g. “scaffold streamlit app”, “add csv upload”, “explain error trace”

4. Minimal “hello check” script:
   * `workspace/hello.py` prints something and reads an env var

## 🧠 Terminology taught

* IDE, CLI/terminal, environment variables
* repo, clone, run command
* Docker, Docker Compose, service, port
* logs, stdout/stderr
* prompt, iteration, context window (conceptual), constraints

## 🧪 System-testable milestones

Supervisor can verify:

* `workspace/setup_notes.md` exists and contains keywords:
  * `docker compose` + `localhost:10000` + `port`
* `workspace/prompting.md` has at least 3 sections (Prompt / Result / Reflection)
* `workspace/hello.py` runs successfully (supervisor runs it)
* Optional “run mode badge”: learner toggles a config file like:
  * `workspace/run_modes.json` containing `{ "usedDocker": true, "usedNpm": true }`

> **Goal:** Ex0 makes learners comfortable with the environment and feedback loop before they build anything.

***

# 🧪 Exercise 1 — Greenfield MVP: “Data Explorer”

## 🎯 Theme

**Build from scratch** (confidence builder).

## 🧩 Scenario

> “Create a lightweight internal tool to explore uploaded CSV data and provided images.”

## ✅ Tasks

From an empty-ish `workspace/` they create:

* `requirements.md` (functional + non-functional)
* `README.md` (how to run + how to use)
* minimal `architecture.md` (very light: modules + data flow)
* Streamlit app (`app.py`) that:
  * displays images from `workspace/images/`
  * uploads CSV
  * shows table
  * shows at least one plot

## 🧠 Terminology taught

* Python, script, module, import
* Streamlit, UI, component
* CSV, parsing, dataframe (if you introduce pandas)
* frontend (conceptual), app lifecycle

## 🧪 System-testable milestones (examples)

* `requirements.md` exists and mentions: `csv`, `plot`, `images`
* `README.md` contains:
  * `streamlit run app.py`
  * basic usage steps
* `app.py`:
  * imports `streamlit`
  * uses `st.file_uploader`
  * calls `st.image`
  * renders a chart (`st.line_chart` or matplotlib/altair)
* Smoke run test: supervisor can start Streamlit headless and confirm it boots

> **Goal:** “I can create a working app with AI assistance and structured docs.”

***

# 🧪 Exercise 2 — Improve a Mess: “Refactor + Fix Bugs (Keep Hidden Feature)”

## 🎯 Theme

Refining software, debugging, refactoring — **now** we introduce the “bad software” pattern.

## 🧩 Scenario

> “A teammate made v0.1 fast. It’s fragile and messy. You must make it maintainable without breaking a hidden feature.”

## ✅ Starting state

You ship a messy implementation (generated or handcrafted), including:

* overly long `app.py`
* duplicated logic
* poor error handling
* at least 2 real bugs
* a hidden feature requirement (documented only in a footnote)

Example hidden feature:

* `?debug=1` shows intermediate simulation output
* or a sidebar toggle “Advanced Mode” must remain

## ✅ Tasks

Learners must:

* refactor into modules (`src/io.py`, `src/simulation.py`, `src/plots.py`)
* improve UX layout
* fix seeded bugs
* preserve hidden feature
* add `how_to_modify.md`

## 🧠 Terminology taught

* refactor, maintainability
* separation of concerns, architecture
* debugging, stack trace, exceptions
* basic code quality practices

## 🧪 System-testable milestones

* `architecture.md` describes module separation
* `how_to_modify.md` exists and points to where to add features
* tests pass:
  * you provide failing tests for the seeded bugs
* refactor checks:
  * `app.py` imports from `src/…`
  * `run_simulation()` exists in `src/simulation.py`
* hidden feature test:
  * verify debug path still reachable (simple code-level check or functional test)

> **Goal:** “I can take imperfect code and turn it into something clean while keeping behaviour.”

***

# 🧪 Exercise 3 — Connect to Others: “API + Collaboration”

## 🎯 Theme

Integrations and system boundaries.

## 🧩 Scenario

> “Other teams want to reuse your simulation. Split it into an API service and connect your app to it.”

## ✅ Tasks

* Create/complete a FastAPI backend with endpoints:
  * `/health`
  * `/simulate`
* Streamlit calls backend via HTTP
* Document API usage in README
* Introduce git workflow:
  * commit discipline
  * optional branch requirement (can be local)

## 🧠 Terminology taught

* backend, server
* API, endpoint, request/response
* JSON, schema, validation
* client/server, data flow
* git commit/branch/merge (light)

## 🧪 System-testable milestones

Supervisor can:

* start backend service and call `/health`
* call `/simulate` with sample payload; validate JSON schema
* confirm Streamlit uses `BACKEND_URL` env var
* optional git checks:
  * at least N commits
  * branch exists with naming convention (if you choose)

> **Goal:** “I can build and connect multiple components and debug integration issues.”

***

# 🧪 Exercise 4 — Production Ready: “Stability + Security + CI + Deployment”

## 🎯 Theme

Make it safe, stable, testable, and deployable.

## 🧩 Scenario

> “This will be used company-wide. It must not crash and must handle malicious/invalid input safely. It needs a deployment story.”

## ✅ Tasks

* Add robust input validation:
  * CSV schema checks
  * file size limits
  * max rows/steps caps
* Improve error handling + user messaging
* Add tests:
  * edge cases + regression tests
  * integration smoke tests (optional)
* Add deployment artifacts:
  * Dockerfile(s), updated compose
  * `deployment.md` explaining local vs production
* Add CI configuration:
  * run tests + lint
  * optional security scanning checks (lightweight)

## 🧠 Terminology taught

* unit vs integration tests
* CI pipeline
* Docker build/run, environment variables
* production vs local environment
* security basics: validation, sanitization, safe file handling
* logging/observability basics (optional)

## 🧪 System-testable milestones

Supervisor runs:

* pytest suite and ensures edge-case coverage exists (at least specific test files)
* lint checks (ruff) and fails on common unsafe patterns (start simple)
* docker build succeeds
* `deployment.md` contains required commands
* security checks:
  * invalid CSV must not crash
  * oversize CSV rejected with message
  * debug/admin feature gated by env var/token (if present)

> **Goal:** “I can ship something that doesn’t just work — it’s safe and reliable.”

***

# Terminology Split (Revised with Exercise 0)

## Exercise 0 (Setup + Prompting)

* IDE, CLI, terminal, environment variables
* Docker, Docker Compose, service, port, logs
* AI tools, prompts, iteration, constraints
* repo, clone, run command

## Exercise 1 (Greenfield Frontend-ish App)

* Python, import/module, script
* Streamlit, UI, components
* CSV parsing, dataframe/table, plotting
* basic docs: README/requirements

## Exercise 2 (Refactor + Debug)

* debugging, exceptions, stack trace
* refactor, maintainability
* architecture, separation of concerns, modules
* hidden requirements / backwards compatibility

## Exercise 3 (Backend + API + Git)

* backend/server, FastAPI
* API endpoint, request/response, JSON schema/validation
* client/server, data flow
* git commit/branch/merge (light)

## Exercise 4 (Stability + Security + Delivery)

* unit/integration testing, regression, coverage (light)
* CI pipeline basics
* deployment, environments, Docker build/run
* input validation, sanitization, robustness, limits
* logging (optional)

***

# Practical Implementation Tip (for your supervisor)

To keep everything testable and consistent, define:

* **exercise-level “contracts”** (required files, required functions, expected endpoints)
* a `rubric.yaml` per exercise
* a “concepts unlocked” list the UI can show as learners progress

This makes it feel like an RPG progression, but for engineering.

***
