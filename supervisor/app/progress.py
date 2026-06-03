import os
import logging
import traceback
import yaml
from pathlib import Path
from typing import Any, Dict, List, Tuple

from checks.file_checks import check_file_exists, check_dir_exists
from checks.markdown_checks import check_markdown_contains
from checks.code_checks import check_python_import, check_function_exists, check_code_contains
from checks.test_runner import run_pytest
from checks.http_checks import check_port_open, check_http_get, check_http_post, check_network_accessible

logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(os.getenv("PROJECT_ROOT", str(Path(__file__).parent.parent.parent)))


def _detect_exercise_count() -> int:
    """Use EXERCISE_COUNT env var, or auto-detect by scanning for exercise{n}/rubric.yaml."""
    env_val = os.getenv("EXERCISE_COUNT")
    if env_val:
        try:
            return max(int(env_val), 1)
        except ValueError:
            logger.warning(f"EXERCISE_COUNT env var is not an integer: {env_val!r} — ignoring")
    n = 1
    while (PROJECT_ROOT / f"exercise{n}" / "rubric.yaml").exists():
        n += 1
    return max(n - 1, 0)  # 0 means no exercises found — handled gracefully


EXERCISE_COUNT = _detect_exercise_count()


def _workspace_path(exercise_num: int) -> Path:
    env_key = f"WORKSPACE_PATH_{exercise_num}"
    default = str(PROJECT_ROOT / f"workspace{exercise_num}")
    return Path(os.getenv(env_key, default))


def _rubric_path(exercise_num: int) -> Path:
    env_key = f"RUBRIC_PATH_{exercise_num}"
    default = str(PROJECT_ROOT / f"exercise{exercise_num}" / "rubric.yaml")
    return Path(os.getenv(env_key, default))


def load_rubric(exercise_num: int = 1) -> dict:
    """
    Load the rubric YAML for the given exercise number.
    Returns a dict with an 'error' key if anything goes wrong,
    so callers can surface it in the UI rather than crashing.
    """
    path = _rubric_path(exercise_num)
    if not path.exists():
        msg = f"rubric.yaml not found at {path}"
        logger.warning(msg)
        return {"_error": msg, "steps": []}
    try:
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)
        if not isinstance(data, dict):
            msg = f"rubric.yaml parsed to {type(data).__name__} instead of a mapping — is it valid YAML?"
            logger.warning(msg)
            return {"_error": msg, "steps": []}
        return data
    except yaml.YAMLError as exc:
        msg = f"YAML parse error in {path}: {exc}"
        logger.warning(msg)
        return {"_error": msg, "steps": []}
    except OSError as exc:
        msg = f"Could not read {path}: {exc}"
        logger.warning(msg)
        return {"_error": msg, "steps": []}


def resolve_path(rel_path: str) -> Path:
    """Resolve a workspace-relative path against the project root."""
    return PROJECT_ROOT / rel_path


def run_single_check(check: Any) -> Tuple[bool, str, str]:
    """
    Run one check dict. Returns (passed, description, error_message).
    Never raises — any exception is caught and returned as a failed check.
    """
    if not isinstance(check, dict):
        return False, repr(check), f"Malformed check (expected a mapping, got {type(check).__name__})"

    try:
        if "file_exists" in check:
            p = resolve_path(check["file_exists"])
            passed = check_file_exists(p)
            return passed, f"File exists: {check['file_exists']}", "" if passed else f"Missing: {check['file_exists']}"

        if "dir_exists" in check:
            p = resolve_path(check["dir_exists"])
            passed = check_dir_exists(p)
            return passed, f"Directory exists: {check['dir_exists']}", "" if passed else f"Missing directory: {check['dir_exists']}"

        if "markdown_contains" in check:
            cfg = check["markdown_contains"]
            if not isinstance(cfg, dict) or "file" not in cfg or "terms" not in cfg:
                return False, "markdown_contains", "Malformed check: needs 'file' and 'terms' keys"
            p = resolve_path(cfg["file"])
            if not p.exists():
                return False, f"Keywords in {cfg['file']}", f"File not found: {cfg['file']}"
            passed, missing = check_markdown_contains(p, cfg["terms"])
            return passed, f"Contains keywords: {cfg['terms']}", "" if passed else f"Missing terms: {missing}"

        if "markdown_not_contains" in check:
            cfg = check["markdown_not_contains"]
            if not isinstance(cfg, dict) or "file" not in cfg or "terms" not in cfg:
                return False, "markdown_not_contains", "Malformed check: needs 'file' and 'terms' keys"
            p = resolve_path(cfg["file"])
            if not p.exists():
                return False, f"Does not contain in {cfg['file']}", f"File not found: {cfg['file']}"
            passed, found = check_markdown_contains(p, cfg["terms"], should_contain=False)
            return passed, f"Does not contain: {cfg['terms']}", "" if passed else f"Found forbidden terms: {found}"

        if "python_import" in check:
            cfg = check["python_import"]
            if not isinstance(cfg, dict) or "file" not in cfg or "module" not in cfg:
                return False, "python_import", "Malformed check: needs 'file' and 'module' keys"
            p = resolve_path(cfg["file"])
            if not p.exists():
                return False, f"Imports {cfg['module']}", f"File not found: {cfg['file']}"
            passed = check_python_import(p, cfg["module"])
            return passed, f"Imports: {cfg['module']}", "" if passed else f"'{cfg['module']}' not imported"

        if "function_exists" in check:
            cfg = check["function_exists"]
            if not isinstance(cfg, dict) or "file" not in cfg or "function" not in cfg:
                return False, "function_exists", "Malformed check: needs 'file' and 'function' keys"
            p = resolve_path(cfg["file"])
            if not p.exists():
                return False, f"Function: {cfg['function']}", f"File not found: {cfg['file']}"
            passed = check_function_exists(p, cfg["function"])
            return passed, f"Function defined: {cfg['function']}", "" if passed else f"'{cfg['function']}' not found"

        if "code_contains" in check:
            cfg = check["code_contains"]
            if not isinstance(cfg, dict) or "file" not in cfg or "pattern" not in cfg:
                return False, "code_contains", "Malformed check: needs 'file' and 'pattern' keys"
            p = resolve_path(cfg["file"])
            if not p.exists():
                return False, f"Code contains: {cfg['pattern']}", f"File not found: {cfg['file']}"
            passed = check_code_contains(p, cfg["pattern"])
            return passed, f"Uses: {cfg['pattern']}", "" if passed else f"'{cfg['pattern']}' not found in code"

        if "pytest" in check:
            p = resolve_path(check["pytest"])
            if not p.exists():
                return False, f"pytest: {check['pytest']}", f"Test directory not found: {check['pytest']}"
            passed, output = run_pytest(p)
            short_output = output[-400:] if len(output) > 400 else output
            return passed, f"pytest: {check['pytest']}", "" if passed else short_output

        if "port_open" in check:
            cfg = check["port_open"]
            if not isinstance(cfg, dict) or "port" not in cfg:
                return False, "port_open", "Malformed check: needs 'port' key"
            return check_port_open(cfg.get("host", "localhost"), int(cfg["port"]))

        if "http_get" in check:
            cfg = check["http_get"]
            if not isinstance(cfg, dict) or "url" not in cfg:
                return False, "http_get", "Malformed check: needs 'url' key"
            return check_http_get(
                cfg["url"],
                expected_status=cfg.get("expected_status", 200),
                response_contains=cfg.get("response_contains"),
            )

        if "http_post" in check:
            cfg = check["http_post"]
            if not isinstance(cfg, dict) or "url" not in cfg:
                return False, "http_post", "Malformed check: needs 'url' key"
            return check_http_post(
                cfg["url"],
                json_body=cfg.get("json"),
                expected_status=cfg.get("expected_status", 200),
                response_contains=cfg.get("response_contains"),
            )

        if "network_accessible" in check:
            cfg = check["network_accessible"]
            if not isinstance(cfg, dict) or "port" not in cfg:
                return False, "network_accessible", "Malformed check: needs 'port' key"
            return check_network_accessible(int(cfg["port"]))

        # Unknown check type — fail softly
        known_keys = {
            "file_exists", "dir_exists", "markdown_contains", "markdown_not_contains",
            "python_import", "function_exists", "code_contains", "pytest",
            "port_open", "http_get", "http_post", "network_accessible",
        }
        keys = set(check.keys())
        return False, str(check), f"Unknown check type. Got key(s): {keys - known_keys}"

    except Exception as exc:
        logger.error(f"Unexpected error running check {check!r}: {exc}\n{traceback.format_exc()}")
        return False, str(check), f"Check crashed: {exc}"


def _parse_step(step: Any, exercise_num: int, step_index: int) -> Dict[str, Any]:
    """
    Parse a single step entry from the rubric, tolerating malformed input.
    Returns a step dict that always has the required UI fields.
    """
    if not isinstance(step, dict):
        return {
            "id": f"step_{step_index}",
            "title": f"Step {step_index + 1} (malformed)",
            "description": f"Expected a mapping, got {type(step).__name__}",
            "hint": "",
            "status": "error",
            "checks": [{"description": "Malformed step definition in rubric.yaml", "passed": False,
                        "error": f"Step {step_index} is not a dict: {step!r}"}],
        }

    step_id = step.get("id") or f"step_{step_index}"
    title = step.get("title") or f"Step {step_index + 1}"
    check_results = []
    all_passed = True

    raw_checks = step.get("checks", [])
    if not isinstance(raw_checks, list):
        raw_checks = []
        check_results.append({
            "description": "'checks' must be a list",
            "passed": False,
            "error": f"Got {type(step.get('checks')).__name__} instead of list",
        })
        all_passed = False

    for check in raw_checks:
        passed, description, error = run_single_check(check)
        check_results.append({"description": description, "passed": passed, "error": error})
        if not passed:
            all_passed = False

    return {
        "id": str(step_id),
        "title": str(title),
        "description": str(step.get("description", "")),
        "hint": str(step.get("hint", "")),
        "status": "complete" if all_passed else "incomplete",
        "checks": check_results,
    }


def compute_progress(exercise_num: int = 1) -> Dict[str, Any]:
    """
    Compute progress for one exercise. Never raises.
    If the rubric is missing or broken, returns a placeholder with an error banner.
    """
    try:
        rubric = load_rubric(exercise_num)
    except Exception as exc:
        logger.error(f"Failed to load rubric for exercise {exercise_num}: {exc}")
        rubric = {"_error": str(exc), "steps": []}

    rubric_error: str = rubric.get("_error", "")
    meta = rubric.get("exercise") if isinstance(rubric.get("exercise"), dict) else {}

    step_results = []
    raw_steps = rubric.get("steps", [])
    if not isinstance(raw_steps, list):
        rubric_error = (rubric_error + f"\n'steps' must be a list, got {type(raw_steps).__name__}").strip()
        raw_steps = []

    for i, step in enumerate(raw_steps):
        try:
            step_results.append(_parse_step(step, exercise_num, i))
        except Exception as exc:
            logger.error(f"Failed to parse step {i} of exercise {exercise_num}: {exc}")
            step_results.append({
                "id": f"step_{i}",
                "title": f"Step {i + 1} (error)",
                "description": "",
                "hint": "",
                "status": "error",
                "checks": [{"description": "Internal error parsing this step", "passed": False, "error": str(exc)}],
            })

    completed = sum(1 for s in step_results if s["status"] == "complete")

    return {
        "num": exercise_num,
        "id": meta.get("id", f"ex{exercise_num}") if meta else f"ex{exercise_num}",
        "title": meta.get("title", f"Exercise {exercise_num}") if meta else f"Exercise {exercise_num}",
        "scenario": meta.get("scenario", "") if meta else "",
        "workspace": meta.get("workspace", f"workspace{exercise_num}") if meta else f"workspace{exercise_num}",
        "start_command": meta.get("start_command", f"cd workspace{exercise_num} && code .") if meta else f"cd workspace{exercise_num} && code .",
        "learning_goals": rubric.get("learning_goals", []) if isinstance(rubric.get("learning_goals"), list) else [],
        "api_endpoints": rubric.get("api_endpoints", []) if isinstance(rubric.get("api_endpoints"), list) else [],
        "rubric_error": rubric_error,
        "steps": step_results,
        "completed": completed,
        "total": len(step_results),
    }


def compute_all_progress() -> List[Dict[str, Any]]:
    """
    Compute progress for all exercises. Never raises.
    If EXERCISE_COUNT is 0, returns an empty list (UI handles the empty state).
    """
    results = []
    for n in range(1, EXERCISE_COUNT + 1):
        try:
            results.append(compute_progress(n))
        except Exception as exc:
            logger.error(f"Failed to compute progress for exercise {n}: {exc}")
            results.append({
                "num": n,
                "id": f"ex{n}",
                "title": f"Exercise {n}",
                "scenario": "",
                "workspace": f"workspace{n}",
                "start_command": f"cd workspace{n} && code .",
                "learning_goals": [],
                "api_endpoints": [],
                "rubric_error": f"Unexpected error: {exc}",
                "steps": [],
                "completed": 0,
                "total": 0,
            })
    return results
