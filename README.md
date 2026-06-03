# Vibecoding Training Platform

A local-first, feedback-driven learning environment for teaching "vibecoding" through structured practice.

## Quick Start

### Docker (recommended)

```bash
docker compose up
```

Then open **http://localhost:10000**

### Local development (without Docker)

```bash
npm run dev
```

> Requires Python 3.11+ and pip.

---

## How it works

1. The **Supervisor** runs at `http://localhost:10000` and watches your work
2. You implement a small data-driven app inside `/workspace`
3. The platform tracks your progress automatically and gives hints when you're stuck
4. Complete all steps to finish the exercise

## Exercise

See [exercise/task.md](exercise/task.md) for the full task description.

Your work area is the `workspace/` folder — **only edit files there**.

---

## Architecture

```
vibecoding-tutorial/
├── supervisor/         # FastAPI platform backend
├── workspace/          # YOUR WORK AREA
└── exercise/           # Task definition and rubric
```

The Supervisor:
- watches `workspace/` for changes
- runs checks and tests on every save
- serves the progress dashboard at `:10000`
- pushes live updates via WebSocket
