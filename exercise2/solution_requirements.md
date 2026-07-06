# Requirements — Lab Equipment Manager

## User

Lab team members who need to track, reserve, and manage shared equipment across multiple rooms.

## Purpose

View which equipment is available, in use, or needs attention. Reserve instruments and identify items due for inspection.

## Must Show

- Equipment name
- Room
- Status (available, in_use, needs_attention)
- Last used date
- Next inspection date
- Owner
- Reservations (user and date)

## Must Not Show

- `id` — internal identifier, not meaningful to users

## Display

Use a Streamlit app with:

- Expandable cards for each equipment item
- Sidebar multiselect for filtering by status
- A "Needs Attention" section highlighting flagged or soon-due equipment
- A reservation form for available equipment

## Done for Now

- All 3 bugs fixed (import, data path, filter logic)
- All existing features working (table, filter, attention list, reservations)
- Automated tests passing with pytest
- One additional feature implemented (search, management, or room filter)
- README with setup and run instructions
