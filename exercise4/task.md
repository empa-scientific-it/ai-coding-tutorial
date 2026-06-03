# Exercise 4: Data Dashboard

## Your Goal

Build a full **Streamlit dashboard** that loads CSV data, displays key metrics, shows charts, and has a sidebar for filtering.

---

## Steps

### 1. Write your requirements

Create `requirements.md` mentioning CSV, charts, and metrics.

### 2. Create the Streamlit app

Create `app.py` with `import streamlit as st` and `import pandas as pd`.

### 3. Add CSV upload

Use `st.file_uploader()` to let users upload a CSV file.

### 4. Display metrics

Use `st.metric()` to display summary statistics (e.g. row count, mean value).

### 5. Display a chart

Use `st.bar_chart()`, `st.line_chart()`, or `st.area_chart()` to visualise the data.

### 6. Add a sidebar

Use `st.sidebar` to add at least one filter or control (e.g. column selector, slider).

### 7. Write tests

Create `tests/test_app.py` with at least one test.

### 8. Add documentation

Create `README.md` with setup and usage instructions.

---

## Running your app

```bash
pip install streamlit pandas
streamlit run app.py
```
