# Exercise: Build a Data Simulation App

## Your Goal

Build a small **Streamlit web app** that lets users upload a CSV, run a simulation on the data, and display a plot of the results.

---

## Steps

### 1. Write your requirements

Create `requirements.md` describing what your app does. Include:
- What data it accepts (CSV)
- What the simulation does
- What the output looks like (plot)

### 2. Create the Streamlit app

Create `app.py` with `import streamlit as st`.

### 3. Add CSV upload

Use `st.file_uploader()` to let users upload a CSV file.

### 4. Implement the simulation

Add a function:

```python
def run_simulation(input_df, steps: int):
    """
    Run a simulation on the input dataframe.
    
    Args:
        input_df: pandas DataFrame with input data
        steps: number of simulation steps to run
    
    Returns:
        pandas DataFrame with simulation results
    """
    ...
```

### 5. Display a plot

Show the simulation results using `st.line_chart()`, `st.bar_chart()`, or `st.pyplot()`.

### 6. Write tests

Create `tests/test_simulation.py` with at least one test for `run_simulation`.

### 7. Document your app

Create `README.md` explaining how to install and run your app.

---

## Running your app

```bash
streamlit run app.py
```

Or with Docker:

```bash
docker compose --profile app up
```

---

## Tips

- You're working inside the `workspace/` folder
- The platform dashboard at `http://localhost:10000` tracks your progress in real time
- Green = done, Red = needs work, click on a step to see the hint
