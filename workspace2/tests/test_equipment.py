# Tests for the Lab Equipment Manager.
#
# Some of these tests CURRENTLY FAIL because of bugs in the starter code.
# Your job: fix the bugs so all tests pass.
#
# Run with:  pytest tests/   (from the workspace2/ directory)

import json
import pytest
import sys
import os
from datetime import datetime, timedelta

# Allow importing from the workspace root
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


# ─── Data loading tests ────────────────────────────────────────────────────────

class TestLoadEquipment:
    def test_load_from_valid_file(self, tmp_path):
        """load_equipment should parse a valid JSON file and return a list."""
        from helpers import load_equipment

        data = [{"id": "eq-001", "name": "Test Device", "status": "available"}]
        json_file = tmp_path / "test.json"
        json_file.write_text(json.dumps(data))

        result = load_equipment(str(json_file))
        assert isinstance(result, list)
        assert len(result) == 1
        assert result[0]["name"] == "Test Device"

    def test_load_missing_file_returns_empty(self):
        """load_equipment should return [] if the file doesn't exist."""
        from helpers import load_equipment

        result = load_equipment("/nonexistent/path/data.json")
        assert result == [], f"Expected [], got {result!r}"

    def test_load_actual_data_file(self):
        """The actual data file should load and contain equipment entries."""
        from helpers import load_equipment

        # This tests that data/equipment.json exists and is valid
        result = load_equipment("data/equipment.json")
        assert len(result) > 0, (
            "No equipment loaded. Check that data/equipment.json exists "
            "and contains valid JSON."
        )


# ─── Filter tests ──────────────────────────────────────────────────────────────

class TestFilterByStatus:
    def test_filter_single_status(self):
        """Filtering by a single status should return matching equipment."""
        from helpers import filter_by_status

        equipment = [
            {"id": "1", "status": "available"},
            {"id": "2", "status": "in_use"},
            {"id": "3", "status": "available"},
        ]
        result = filter_by_status(equipment, ["available"])
        assert len(result) == 2, (
            f"Expected 2 items with status 'available', got {len(result)}. "
            f"Hint: does filter_by_status handle a list of statuses correctly?"
        )

    def test_filter_multiple_statuses(self):
        """Filtering by multiple statuses should return all matching equipment.

        BUG 3: The buggy code compares eq['status'] == statuses (a list),
        which always returns False. It should use 'in' instead.
        """
        from helpers import filter_by_status

        equipment = [
            {"id": "1", "status": "available"},
            {"id": "2", "status": "in_use"},
            {"id": "3", "status": "needs_attention"},
        ]
        result = filter_by_status(equipment, ["available", "in_use"])
        assert len(result) == 2, (
            f"Expected 2 items (available + in_use), got {len(result)}. "
            f"Hint: check how filter_by_status compares status values."
        )

    def test_filter_empty_statuses_returns_all(self):
        """Filtering with an empty list should return all equipment."""
        from helpers import filter_by_status

        equipment = [
            {"id": "1", "status": "available"},
            {"id": "2", "status": "in_use"},
        ]
        result = filter_by_status(equipment, [])
        assert len(result) == 2


# ─── Attention filter tests ───────────────────────────────────────────────────

class TestGetAttentionNeeded:
    def test_finds_needs_attention_status(self):
        """Equipment with status 'needs_attention' should be flagged."""
        from helpers import get_attention_needed

        equipment = [
            {"id": "1", "status": "available", "next_inspection": "2099-01-01"},
            {"id": "2", "status": "needs_attention", "next_inspection": "2099-01-01"},
        ]
        result = get_attention_needed(equipment)
        assert len(result) == 1
        assert result[0]["id"] == "2"

    def test_finds_upcoming_inspection(self):
        """Equipment with inspection in the next 30 days should be flagged."""
        from helpers import get_attention_needed

        soon = (datetime.now() + timedelta(days=10)).strftime("%Y-%m-%d")
        far = (datetime.now() + timedelta(days=90)).strftime("%Y-%m-%d")

        equipment = [
            {"id": "1", "status": "available", "next_inspection": soon},
            {"id": "2", "status": "available", "next_inspection": far},
        ]
        result = get_attention_needed(equipment)
        assert len(result) == 1
        assert result[0]["id"] == "1"


# ─── Reservation tests ────────────────────────────────────────────────────────

class TestAddReservation:
    def test_add_reservation_success(self):
        """Adding a reservation to existing equipment should return True."""
        from helpers import add_reservation

        equipment = [{"id": "eq-001", "name": "Test", "reservations": []}]
        result = add_reservation(equipment, "eq-001", "Alice", "2026-08-01")
        assert result is True
        assert len(equipment[0]["reservations"]) == 1
        assert equipment[0]["reservations"][0]["user"] == "Alice"

    def test_add_reservation_unknown_id(self):
        """Adding a reservation for a non-existent ID should return False."""
        from helpers import add_reservation

        equipment = [{"id": "eq-001", "name": "Test", "reservations": []}]
        result = add_reservation(equipment, "eq-999", "Bob", "2026-08-01")
        assert result is False
