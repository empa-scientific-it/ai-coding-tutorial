# Exercise 2: CSV Data Explorer

## Your Goal

Build a **Streamlit app** that lets users upload a CSV file and explore the data as a table.

---

## Steps

### 1. Write your requirements

Create `requirements.md` mentioning CSV and dataframe.

### 2. Create the Streamlit app

Create `app.py` with `import streamlit as st` and `import pandas as pd`.

### 3. Add CSV upload

Use `st.file_uploader()` to let users upload a CSV file.

### 4. Display the data

Read the CSV with `pd.read_csv()` and display it with `st.dataframe()`.

### 5. Add documentation

Create `README.md` with instructions on how to run your app.

---

## Running your app

```bash
pip install streamlit pandas
streamlit run app.py
```
