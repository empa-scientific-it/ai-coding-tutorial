***

````markdown
# Vibecoding Training Platform – Meta Requirements

## 🎯 Goal

Provide a self-contained training environment where users can learn “vibecoding” by:

- implementing a small data-driven web app (Streamlit)
- iteratively refining requirements, code, and documentation
- receiving continuous automated feedback
- working in a structured, observable environment

The system should run locally with minimal setup and provide real-time progress tracking.

---

## 🚀 Core User Experience

1. User clones the repository
2. Runs:
   ```bash
   npm run dev
````

or

```bash
docker compose up
```

3. Opens:
   ```
   http://localhost:10000
   ```

4. The platform:
   * shows the exercise steps
   * tracks progress automatically
   * gives hints when stuck
   * runs validation/tests
   * displays feedback continuously

5. User works only inside:
   ```
   /workspace
   ```

***

## 🧱 High-Level Architecture

### Two main parts:

#### 1. Supervisor (Platform)

* Runs on `localhost:10000`
* Tracks progress
* Runs checks/tests
* Provides feedback + hints

#### 2. Workspace (Learner Area)

* Contains the task implementation
* User edits files here
* Includes Streamlit app + logic + docs

***

## 🛠️ Tech Stack

### Supervisor

* **FastAPI** (API + dashboard backend)
* **watchdog** (file watching)
* **pytest** (validation)
* optional:
  * `ruff`, `mypy` (code quality)

### Workspace (Learner App)

* **Python**
* **Streamlit**

### Runtime

* **Docker Compose** (primary execution)
* optional wrapper:
  * `npm run dev`

***

## 📁 Rough File Structure

```text
vibecoding-training/
│
├─ README.md                  # entrypoint for users
├─ package.json              # dev command wrapper
├─ docker-compose.yml        # main runtime
│
├─ supervisor/               # platform backend
│  ├─ app/
│  │  ├─ main.py             # FastAPI entrypoint
│  │
│  │  ├─ watcher.py         # watches workspace changes
│  │  ├─ progress.py        # computes step status
│  │
│  │  ├─ checks/            # all validation logic
│  │  │  ├─ file_checks.py
│  │  │  ├─ markdown_checks.py
│  │  │  ├─ code_checks.py
│  │  │  └─ test_runner.py
│  │
│  │  ├─ hints/
│  │  │  └─ hints.yaml       # step-based hints
│  │
│  │  └─ api/
│  │     ├─ routes.py        # REST endpoints
│  │     └─ websocket.py     # live updates
│  │
│  ├─ pyproject.toml
│  └─ Dockerfile
│
├─ workspace/                # USER WORK AREA
│  └─ README.md
│
├─ exercise/                 # definition of the task
│  ├─ task.md
│  ├─ expected_behaviour.md
│  └─ rubric.yaml            # step definitions + checks
```

***

## 📚 Exercise Concept

The learner builds a small web app that:

* displays images
* uploads and parses a CSV
* runs a simulation
* outputs a plot
* provides explanation/output

***

## ✅ Example Requirements (Contract)

The final solution should:

1. Run with:
   ```bash
   streamlit run app.py
   ```

2. Include:
   * image display
   * CSV upload
   * simulation logic
   * plot output

3. Provide:
   * `README.md`
   * `requirements.md`

4. Implement a function:

   ```python
   def run_simulation(input_df, steps: int):
       ...
   ```

***

## 🔍 Progress Tracking Model

Progress is step-based.

Example:

```yaml
steps:
  - id: requirements
    title: Write requirements
    checks:
      - file_exists: workspace/requirements.md
      - markdown_contains:
          terms: [csv, simulation, plot]

  - id: app_created
    title: Create Streamlit app
    checks:
      - file_exists: workspace/app.py
      - python_import: streamlit

  - id: simulation
    title: Implement simulation
    checks:
      - pytest: workspace/tests

  - id: final
    title: Final validation
    checks:
      - app_runs: true
```

***

## 🔄 Supervisor Responsibilities

The supervisor must:

* watch `workspace/` for changes
* recompute progress automatically
* expose status via API
* display in UI (optoinal, depending on progress)
* run tests safely
* provide hints for failing steps

***

## 🧠 Feedback & Hint System

Each step can include:

* ✅ success condition
* ❌ failure reason
* 💡 hint text
* 🔗 suggested next action (or AI prompt idea)

Example:

```yaml
hints:
  missing_csv:
    message: "Your app does not handle CSV uploads yet."
    suggestion: "Try adding st.file_uploader in Streamlit."
```

***

## 🔒 Execution & Safety

* All execution must happen inside Docker
* Workspace code is treated as untrusted
* Apply:
  * timeouts
  * resource limits
  * isolated containers

***

## 🪜 Development Roadmap

### MVP

* FastAPI supervisor
* basic UI
* file-based checks
* pytest integration
* static hints

### Next

* live updates (WebSockets)
* better UI
* run-tests button
* logs visualization

### Advanced

* multiple exercises
* scoring/rubric
* AI-assisted feedback
* instructor mode

***

## 🧩 Design Principles

* **Low friction startup**
* **Immediate feedback**
* **Deterministic validation first**
* **Clear contracts for learners**
* **Separation of system vs workspace**
* **Incremental complexity**
***
## ✅ Summary

This system is a:

> Local-first, containerized, feedback-driven learning platform
> for teaching vibecoding through structured practice.

Core idea:

* Learners build → System observes → Feedback loops continuously
***