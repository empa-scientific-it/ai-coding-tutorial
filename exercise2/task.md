# Exercise 2: Lab Equipment Manager (Fix the Bugs)

## Your Goal

A colleague quickly built a **Streamlit app** for managing lab equipment. It's broken. Your job is to fix it.

---

## The Bugs

There are **3 bugs** in this code, each a different kind of problem:

1. **🔴 Crash on startup** — The app won't even start. Read the error message carefully.
2. **🟡 Silent failure** — The app starts, but shows no data. No error message. Something is just… missing.
3. **🟠 Logic error** — A feature doesn't work correctly when you use it a certain way.

---

## Steps

### 1. Try to run the app

```bash
streamlit run app.py
```

Read the error. Fix it.

### 2. Get the data to show up

The app starts now but shows "No equipment data found." Figure out why.

### 3. Fix the filter

Use the sidebar to filter by multiple statuses. Does it work? Check the filter function.

### 4. Run the tests

```bash
pytest tests/
```

Fix anything that's still failing.

### 5. Fill out requirements.md

Answer the questions in the template.

### 6. Write a README

Create `README.md` with instructions for running the app.

---

## Workspace Structure

```
workspace2/
├── app.py              ← the buggy app
├── helpers.py           ← helper functions (also has a bug)
├── data/
│   └── equipment.json   ← the equipment data
├── tests/
│   └── test_equipment.py
├── requirements.md      ← fill this in
├── requirements.txt     ← Python dependencies
└── README.md            ← write this
```
