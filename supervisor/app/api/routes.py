import json
import asyncio
from typing import Optional

import requests as _req
from fastapi import APIRouter, HTTPException, Query

from progress import compute_progress, compute_all_progress, EXERCISE_COUNT

router = APIRouter(tags=["progress"])


@router.get("/exercises")
async def get_all_exercises():
    """Return progress for all exercises as a list."""
    return compute_all_progress()


@router.get("/exercises/{exercise_num}")
async def get_exercise(exercise_num: int):
    """Return progress for a specific exercise (1-based)."""
    if exercise_num < 1 or exercise_num > EXERCISE_COUNT:
        raise HTTPException(status_code=404, detail=f"Exercise {exercise_num} not found")
    return compute_progress(exercise_num)


# Keep /progress as an alias for backward compat
@router.get("/progress")
async def get_all_progress():
    return compute_all_progress()


@router.get("/health")
async def health():
    return {"status": "ok", "exercise_count": EXERCISE_COUNT}


@router.get("/probe")
async def probe(
    url: str = Query(..., description="URL to probe"),
    method: str = Query("GET", description="HTTP method: GET or POST"),
    body: Optional[str] = Query(None, description="JSON body for POST requests"),
):
    """
    Proxy an HTTP request from the supervisor to an arbitrary URL.
    Used by the interactive API tester in the dashboard UI.
    The actual request is made server-side to avoid CORS issues.
    """
    ALLOWED_METHODS = {"GET", "POST"}
    if method.upper() not in ALLOWED_METHODS:
        raise HTTPException(status_code=400, detail=f"Method must be one of {ALLOWED_METHODS}")

    # Only allow probing localhost/private network targets (security guard)
    from urllib.parse import urlparse
    parsed = urlparse(url)
    host = parsed.hostname or ""
    safe_hosts = {"localhost", "127.0.0.1", "0.0.0.0", "::1", "ai-coding.app.empa.ch"}
    if not (host in safe_hosts or host.endswith(".empa.ch") or host.startswith("192.168.") or host.startswith("10.")):
        raise HTTPException(status_code=403, detail="Probe is limited to localhost/LAN/Empa targets")

    def _do_request():
        try:
            if method.upper() == "GET":
                r = _req.get(url, timeout=5)
            else:
                json_body = json.loads(body) if body else None
                r = _req.post(url, json=json_body, timeout=5)
            try:
                resp_json = r.json()
            except Exception:
                resp_json = None
            return {
                "ok": True,
                "status_code": r.status_code,
                "body": r.text[:2000],
                "json": resp_json,
            }
        except _req.exceptions.ConnectionError as e:
            return {"ok": False, "status_code": None, "body": f"Connection refused: {e}", "json": None}
        except _req.exceptions.Timeout:
            return {"ok": False, "status_code": None, "body": "Request timed out after 5s", "json": None}
        except Exception as e:
            return {"ok": False, "status_code": None, "body": str(e), "json": None}

    return await asyncio.to_thread(_do_request)
