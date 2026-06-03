# Expected Behaviour

The completed solution must satisfy all of the following:

## Functional Requirements

### 1. App runs without errors

```bash
streamlit run app.py
```

Starts successfully with no import errors or crashes.

### 2. CSV Upload

- The app presents a file upload widget
- Accepts `.csv` files
- Reads the CSV into a pandas DataFrame

### 3. Simulation

The function `run_simulation(input_df, steps: int)` must:
- Accept a pandas DataFrame as input
- Accept a positive integer `steps`
- Return a pandas DataFrame or Series with results
- Not crash on a simple numeric CSV

### 4. Plot Output

- After running the simulation, the app displays a chart
- The chart reflects the simulation output (not just raw input)

### 5. User Controls

- At minimum, a slider or input for the number of simulation steps

## Documentation Requirements

| File | Contents |
|------|----------|
| `README.md` | Setup instructions, how to run, short description |
| `requirements.md` | Describes CSV input, simulation logic, and plot output |

## Test Requirements

- `tests/` directory exists
- At least one test calls `run_simulation` and asserts a non-None result
- All tests pass with `pytest tests/`

## Example Minimal Implementation

```python
import streamlit as st
import pandas as pd

def run_simulation(input_df: pd.DataFrame, steps: int) -> pd.DataFrame:
    result = input_df.copy()
    for _ in range(steps):
        result = result * 1.05  # grow by 5% each step
    return result

st.title("Data Simulation App")
uploaded = st.file_uploader("Upload CSV", type="csv")
steps = st.slider("Simulation steps", 1, 100, 10)

if uploaded:
    df = pd.read_csv(uploaded)
    result = run_simulation(df, steps)
    st.line_chart(result)
```
