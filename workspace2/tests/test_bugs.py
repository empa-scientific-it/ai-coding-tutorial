# Pre-written failing tests for Exercise 2.
#
# These tests are CURRENTLY FAILING on the messy starter code in app.py.
# Your job:
#   1. Refactor the functions into src/io.py and src/simulation.py
#   2. Fix the two bugs so all tests pass
#
# Run with:  pytest tests/   (from the workspace2/ directory)

import pandas as pd
import pytest
import sys
import os

# Allow importing from the workspace root and src/
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


# ─── Simulation tests ──────────────────────────────────────────────────────────

class TestRunSimulation:
    def test_exact_step_count(self):
        """Bug 2: run_simulation must apply exactly `steps` growth cycles.

        The buggy code runs range(steps - 1), which applies one fewer cycle.
        After 4 steps at 10% growth on 100.0: expected = 100 * 1.1^4 = 146.41
        """
        from src.simulation import run_simulation

        df = pd.DataFrame({"value": [100.0]})
        result = run_simulation(df, steps=4)

        expected = round(100.0 * (1.1 ** 4), 6)
        actual   = round(float(result["value"].iloc[0]), 6)

        assert actual == pytest.approx(expected, rel=1e-4), (
            f"Expected {expected:.4f} (4 full growth steps), got {actual:.4f}. "
            f"Hint: check the loop in run_simulation — is it range(steps) or range(steps-1)?"
        )

    def test_zero_steps_returns_unchanged(self):
        """run_simulation with steps=0 should return the original data unchanged."""
        from src.simulation import run_simulation

        df = pd.DataFrame({"value": [50.0, 75.0]})
        result = run_simulation(df, steps=0)

        assert float(result["value"].iloc[0]) == pytest.approx(50.0)
        assert float(result["value"].iloc[1]) == pytest.approx(75.0)

    def test_returns_dataframe(self):
        """run_simulation must return a pandas DataFrame, not a list or other type."""
        from src.simulation import run_simulation

        df = pd.DataFrame({"a": [1.0], "b": [2.0]})
        result = run_simulation(df, steps=3)
        assert isinstance(result, pd.DataFrame), (
            f"Expected pd.DataFrame, got {type(result).__name__}"
        )

    def test_multiple_columns(self):
        """run_simulation should grow all numeric columns, not just the first."""
        from src.simulation import run_simulation

        df = pd.DataFrame({"x": [10.0], "y": [20.0]})
        result = run_simulation(df, steps=1)

        assert float(result["x"].iloc[0]) == pytest.approx(11.0)
        assert float(result["y"].iloc[0]) == pytest.approx(22.0)


# ─── Image loader tests ────────────────────────────────────────────────────────

class TestLoadImages:
    def test_missing_folder_returns_empty_list(self):
        """Bug 1: load_images must return [] for a non-existent folder, not crash.

        The buggy code calls os.listdir() unconditionally, which raises
        FileNotFoundError when the folder doesn't exist.
        """
        from src.io import load_images

        result = load_images("/nonexistent/path/xyz_does_not_exist_42")
        assert result == [], (
            f"Expected [], got {result!r}. "
            "Hint: add an os.path.exists() check before os.listdir()."
        )

    def test_existing_folder_lists_image_files(self, tmp_path):
        """load_images should return paths to image files in the folder."""
        from src.io import load_images

        (tmp_path / "photo.png").touch()
        (tmp_path / "chart.jpg").touch()
        (tmp_path / "notes.txt").touch()   # should be excluded

        result = load_images(str(tmp_path))
        assert len(result) == 2, f"Expected 2 image files, got {len(result)}: {result}"

    def test_empty_folder_returns_empty_list(self, tmp_path):
        """load_images on an empty folder should return []."""
        from src.io import load_images

        result = load_images(str(tmp_path))
        assert result == []
