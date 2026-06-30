# Vibecoding Training Platform Architecture

This document describes the high-level architecture of the training platform. Designed to be simple, local-first, and highly extensible.

---

## High-Level Overview

The system follows an **Observer / Monitored Sandboxes** architecture. The **Supervisor** monitors file changes in the learner's **Workspaces** and runs automated validations against defined **Rubrics**.

```mermaid
graph TD
    subgraph Supervisor [Supervisor Service: Port 10000]
        Dashboard[Frontend Dashboard: index.html]
        API[FastAPI Backend: main.py]
        Watcher[File Watcher: watchdog]
        Runner[Check Runner: progress.py & checks/]
    end

    subgraph Exercises [Exercise Configurations]
        Rubrics[rubric.yaml files]
    end

    subgraph LearnerWorkspaces [Learner Workspaces]
        WS1[Workspace 1: Streamlit Port 8501]
        WS2[Workspace 2: Streamlit Port 8502]
        WS3[Workspace 3: Streamlit Port 8503]
        WS4[Workspace 4: Streamlit Port 8504]
    end

    Watcher -- Watches fs events --> LearnerWorkspaces
    API -- Reads config --> Rubrics
    Watcher -- Triggers check run --> Runner
    Runner -- Executes checks on --> LearnerWorkspaces
    Runner -- Returns status --> API
    API -- Pushes progress via WebSockets --> Dashboard
```

---

## Core Components

### 1. Supervisor (Platform Backend & Dashboard)
* **API (`supervisor/app/main.py`)**: A FastAPI application serving the dashboard and progress tracking endpoints.
* **File Watcher (`supervisor/app/watcher.py`)**: Uses `watchdog` to monitor `workspace{n}` folders recursively. Changes automatically trigger re-evaluation of step progress.
* **Progress Engine (`supervisor/app/progress.py`)**: Loads `rubric.yaml` configuration for the active exercises and executes checking functions.
* **Checks Library (`supervisor/app/checks/`)**: Reusable modular validators including:
  * File and folder checks (`file_checks.py`)
  * Markdown file content queries (`markdown_checks.py`)
  * Abstract Syntax Tree (AST) & import verification (`code_checks.py`)
  * Automatic `pytest` test runner (`test_runner.py`)
  * TCP port, HTTP endpoints, and network status probes (`http_checks.py`)
* **Dashboard Frontend (`supervisor/app/templates/index.html`)**: HTML/JS dashboard showing step status and real-time validation feedback updated via WebSockets (`/ws`).

### 2. Learner Workspaces (`workspace1/` to `workspace4/`)
* Isolated folders where learners write their solutions.
* Pre-configured in `docker-compose.yml` to run Streamlit servers (exposed on ports `8501`-`8504`).

### 3. Exercises (`exercise1/` to `exercise4/`)
* **Rubrics (`rubric.yaml`)**: Define milestones, learning goals, tasks, and list of checks to run.
* **Tasks (`task.md`)**: The user-facing instructions.

---

## Data Flow (Loop)

1. **User saves a file** in a active workspace folder.
2. **File Watcher** detects the modification and debounces the change.
3. **Progress Engine** recomputes validation steps:
   - Evaluates each check under the current step list in `rubric.yaml`.
4. **WebSocket Connection** broadcasts the updated exercises payload `{"type": "all_exercises", "data": [...]}` to the Dashboard.
5. **Dashboard UI** refreshes step indicators, progress bars, and lists hints instantly.

---

## How to Extend / Update

* **Add a new check type**: Add a checking function in `supervisor/app/checks/` and register it in `run_single_check` in `supervisor/app/progress.py`.
* **Add a new exercise**: 
  1. Create `exercise{N}/` containing a `rubric.yaml` and `task.md`.
  2. Create a matching `workspace{N}/` folder.
  3. Define matching services in `docker-compose.yml` and increment `EXERCISE_COUNT`.
