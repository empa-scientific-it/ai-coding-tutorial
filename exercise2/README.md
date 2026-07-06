# Exercise 2 — Fix the Lab Equipment Manager

## Overview

A colleague quickly built a Streamlit app for managing lab equipment. It has some bugs. Your job is to fix them, create reasonable tests, and document your work.

## Theme

Debugging, reading error messages, understanding silent failures, running tests.

## Bugs in the Code

1. **Import crash** — immediate error, clear stack trace → teaches reading error messages
2. **Filename mismatch** — app runs but shows empty → teaches investigating silent failures
3. **Logic error** — feature works partially → teaches reading and understanding code

## Current Workspace Structure

```
workspace2/
├── data/
│   └── equipment.json        ← equipment data (JSON)
├── app.py                    ← buggy Streamlit app
├── helpers.py                ← helper functions (also buggy)
├── requirements.md           ← fill this in
└── requirements.txt          ← Python dependencies
```

## How to Start

1. Open `workspace2/` in your editor
2. Try `streamlit run app.py` — it will crash
3. Read the error and start fixing
