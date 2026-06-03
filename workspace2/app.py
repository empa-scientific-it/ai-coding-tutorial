# Data Explorer v0.1
# quick prototype — made in one session, gets the job done
# TODO: someone please clean this up before we ship

import streamlit as st
import pandas as pd
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# ── Config ─────────────────────────────────────────────────────────────────────
GROWTH_RATE = 0.1
IMAGE_DIR = "images"   # relative to where you run streamlit from


# ── Data loading ────────────────────────────────────────────────────────────────
def load_csv(file):
    if file is None:
        return None
    df = pd.read_csv(file)
    return df


def load_csv_again(file):          # oops — copy-paste from above, never removed
    if file is None:
        return None
    df = pd.read_csv(file)
    return df


# ── Image loading ───────────────────────────────────────────────────────────────
def load_images(folder):
    # BUG 1: no existence check — crashes with FileNotFoundError when folder is missing
    files = os.listdir(folder)
    return [os.path.join(folder, f) for f in files
            if f.lower().endswith(('.png', '.jpg', '.jpeg'))]


# ── Simulation ─────────────────────────────────────────────────────────────────
def run_simulation(df: pd.DataFrame, steps: int) -> pd.DataFrame:
    """Simulate compound growth over N steps at GROWTH_RATE per step."""
    result = df.select_dtypes(include='number').copy()
    for i in range(steps - 1):    # BUG 2: off-by-one — applies steps-1 iterations instead of steps
        result = result * (1 + GROWTH_RATE)
    return result


# ── Plotting ────────────────────────────────────────────────────────────────────
def make_plot(data, title="Chart"):
    fig, ax = plt.subplots(figsize=(8, 4))
    for col in data.columns:
        ax.plot(data[col], label=col)
    ax.set_title(title)
    ax.legend()
    plt.tight_layout()
    return fig


def make_plot_again(data, title="Chart"):   # duplicate — forgot we already had this
    fig, ax = plt.subplots(figsize=(8, 4))
    for col in data.columns:
        ax.plot(data[col], label=col)
    ax.set_title(title)
    ax.legend()
    plt.tight_layout()
    return fig


# ── App ─────────────────────────────────────────────────────────────────────────
st.set_page_config(page_title="Data Explorer v0.1", layout="wide")
st.title("📊 Data Explorer v0.1")
st.caption("quick prototype — don't judge the code")

# Images section
st.header("Images")
image_paths = load_images(IMAGE_DIR)   # will crash if IMAGE_DIR doesn't exist
if image_paths:
    cols = st.columns(min(3, len(image_paths)))
    for i, path in enumerate(image_paths[:3]):
        cols[i % 3].image(path, use_column_width=True)
else:
    st.info("No images found in the images/ folder.")

st.divider()

# CSV upload & simulation
st.header("Data Upload & Simulation")
uploaded = st.file_uploader("Upload a CSV file", type=["csv"])

df  = load_csv(uploaded)
df2 = load_csv_again(uploaded)   # called twice — pointless but harmless

if df is not None:
    st.subheader("Raw Data")
    st.dataframe(df, use_container_width=True)

    col_left, col_right = st.columns([2, 1])

    with col_right:
        st.subheader("Controls")
        steps = st.slider("Simulation steps", min_value=1, max_value=50, value=10)
        run_btn = st.button("▶ Run Simulation", use_container_width=True)

    with col_left:
        st.subheader("Simulation Output")
        if run_btn:
            result = run_simulation(df, steps)
            st.dataframe(result, use_container_width=True)
            st.pyplot(make_plot(result, title=f"After {steps} growth steps"))

    # Raw data plot — duplicated logic from make_plot above
    st.subheader("Raw Data Plot")
    numeric = df.select_dtypes(include='number')
    if not numeric.empty:
        st.pyplot(make_plot_again(numeric, title="Raw Input Data"))

    # ── HIDDEN FEATURE ──────────────────────────────────────────────────────────
    # Add ?debug=1 to the URL to reveal intermediate simulation steps.
    # Used by the QA team for manual verification — DO NOT REMOVE.
    if st.query_params.get("debug") == "1":
        st.divider()
        st.subheader("🔍 Debug: Intermediate Steps")
        numeric_df = df.select_dtypes(include='number').copy()
        debug_rows = {"step_0": numeric_df.mean()}
        current = numeric_df.copy()
        for step in range(1, steps + 1):
            current = current * (1 + GROWTH_RATE)
            debug_rows[f"step_{step}"] = current.mean()
        debug_df = pd.DataFrame(debug_rows).T
        st.dataframe(debug_df)
        st.line_chart(debug_df)

else:
    st.info("Upload a CSV to get started.")
    st.caption("No CSV? Try: data/sample.csv in this workspace.")

st.divider()
st.caption("Data Explorer v0.1 · Built with Streamlit")
st.caption("Data Explorer v0.1 · Built with Streamlit")   # accidental duplicate line
