import logging
import subprocess
import sys
from pathlib import Path
from typing import Tuple

logger = logging.getLogger(__name__)

TIMEOUT_SECONDS = 30


def run_pytest(test_path: Path) -> Tuple[bool, str]:
    """Run pytest on the given path. Returns (passed, output)."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pytest", str(test_path), "-v", "--tb=short", "--no-header", "-q"],
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS,
        )
        output = result.stdout + result.stderr
        return result.returncode == 0, output
    except subprocess.TimeoutExpired:
        return False, f"Tests timed out after {TIMEOUT_SECONDS}s"
    except FileNotFoundError:
        return False, "pytest not found — is it installed?"
    except Exception as exc:
        logger.error(f"Error running pytest on {test_path}: {exc}")
        return False, str(exc)
