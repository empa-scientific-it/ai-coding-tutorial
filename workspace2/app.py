# Lab Equipment Manager
# Built quickly by a colleague — needs some fixes before it's usable.

import streamlit as st
from datetime import date
from utils import load_equipment, filter_by_status, get_attention_needed, add_reservation


# ── Config ────────────────────────────────────────────────────────────────────
DATA_PATH = "data/lab_equipment.json"   # BUG 2: the actual file is data/equipment.json


# ── App ───────────────────────────────────────────────────────────────────────
st.set_page_config(page_title="Lab Equipment Manager", layout="wide")
st.title("🔬 Lab Equipment Manager")
st.caption("Track availability, reserve instruments, manage your lab.")

# Load data
equipment = load_equipment(DATA_PATH)

if not equipment:
    st.warning("No equipment data found. Check the data folder.")
    st.stop()


# ── Sidebar: Filters ─────────────────────────────────────────────────────────
st.sidebar.header("Filters")

all_statuses = sorted(set(eq.get("status", "unknown") for eq in equipment))
selected_statuses = st.sidebar.multiselect(
    "Status",
    options=all_statuses,
    default=all_statuses,
)

# BUG 3: filter_by_status compares eq["status"] == statuses (list),
# which always returns an empty list when multiple statuses are selected
filtered = filter_by_status(equipment, selected_statuses)


# ── Main: Equipment Table ────────────────────────────────────────────────────
st.header(f"Equipment ({len(filtered)} shown)")

if filtered:
    for eq in filtered:
        status_emoji = {
            "available": "🟢",
            "in_use": "🔵",
            "needs_attention": "🟠",
        }.get(eq["status"], "⚪")

        with st.expander(f"{status_emoji} {eq['name']} — Room {eq['room']}"):
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Status:** {eq['status']}")
                st.write(f"**Owner:** {eq['owner']}")
                st.write(f"**Last used:** {eq['last_used']}")
            with col2:
                st.write(f"**Next inspection:** {eq['next_inspection']}")
                reservations = eq.get("reservations", [])
                if reservations:
                    st.write(f"**Reservations:** {len(reservations)}")
                    for r in reservations:
                        st.write(f"  - {r['user']} on {r['date']}")
                else:
                    st.write("**Reservations:** None")
else:
    st.info("No equipment matches the selected filters.")


# ── Needs Attention ──────────────────────────────────────────────────────────
st.divider()
st.header("⚠️ Needs Attention")

attention = get_attention_needed(equipment)
if attention:
    for eq in attention:
        st.warning(f"**{eq['name']}** (Room {eq['room']}) — Inspection due: {eq['next_inspection']}")
else:
    st.success("All equipment is in good shape!")


# ── Reserve Equipment ────────────────────────────────────────────────────────
st.divider()
st.header("📅 Reserve Equipment")

available_eq = [eq for eq in equipment if eq["status"] == "available"]
if available_eq:
    eq_names = {eq["name"]: eq["id"] for eq in available_eq}
    selected_name = st.selectbox("Select equipment", list(eq_names.keys()))
    selected_id = eq_names[selected_name]

    col1, col2 = st.columns(2)
    with col1:
        res_user = st.text_input("Your name")
    with col2:
        res_date = st.date_input("Reservation date", min_value=date.today())

    if st.button("Reserve", use_container_width=True):
        if res_user:
            success = add_reservation(equipment, selected_id, res_user, str(res_date))
            if success:
                st.success(f"Reserved {selected_name} for {res_user} on {res_date}")
                st.rerun()
            else:
                st.error("Could not find the equipment. Please try again.")
        else:
            st.error("Please enter your name.")
else:
    st.info("No equipment currently available for reservation.")


st.divider()
st.caption("Lab Equipment Manager · Built with Streamlit")
