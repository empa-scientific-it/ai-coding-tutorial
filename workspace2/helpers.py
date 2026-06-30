"""
Helper functions for the Lab Equipment Manager.
Handles data loading, filtering, and reservation logic.
"""

import json
from pathlib import Path
from datetime import datetime


def load_equipment(path: str) -> list:
    """Load equipment data from a JSON file.

    Args:
        path: Path to the JSON file.

    Returns:
        List of equipment dicts, or empty list if file not found.
    """
    file_path = Path(path)
    if not file_path.exists():
        return []
    with open(file_path, encoding="utf-8") as f:
        return json.load(f)


def filter_by_status(equipment: list, statuses: list) -> list:
    """Filter equipment list by one or more status values.

    Args:
        equipment: List of equipment dicts.
        statuses: List of status strings to keep.

    Returns:
        Filtered list of equipment.
    """
    if not statuses:
        return equipment
    # BUG 3: uses == instead of 'in' — works for single status but breaks
    # when multiple statuses are selected (compares string to list)
    return [eq for eq in equipment if eq.get("status") == statuses]


def get_attention_needed(equipment: list) -> list:
    """Return equipment that needs attention or has an upcoming inspection.

    Args:
        equipment: List of equipment dicts.

    Returns:
        List of equipment needing attention.
    """
    result = []
    today = datetime.now().date()
    for eq in equipment:
        if eq.get("status") == "needs_attention":
            result.append(eq)
        elif eq.get("next_inspection"):
            try:
                insp_date = datetime.strptime(eq["next_inspection"], "%Y-%m-%d").date()
                days_until = (insp_date - today).days
                if days_until <= 30:
                    result.append(eq)
            except ValueError:
                pass
    return result


def add_reservation(equipment: list, equipment_id: str, user: str, date: str) -> bool:
    """Add a reservation to a piece of equipment.

    Args:
        equipment: List of equipment dicts (modified in place).
        equipment_id: The equipment ID to reserve.
        user: Name of the person reserving.
        date: Date string (YYYY-MM-DD).

    Returns:
        True if reservation was added, False if equipment not found.
    """
    for eq in equipment:
        if eq["id"] == equipment_id:
            if "reservations" not in eq:
                eq["reservations"] = []
            eq["reservations"].append({"user": user, "date": date})
            return True
    return False
