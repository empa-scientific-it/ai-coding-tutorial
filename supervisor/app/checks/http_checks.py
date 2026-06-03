"""
HTTP and network connectivity checks for rubric evaluation.
"""

import socket
import logging
from typing import Optional, Tuple, Any

logger = logging.getLogger(__name__)

try:
    import requests as _req
    _HAS_REQUESTS = True
except ImportError:
    _HAS_REQUESTS = False


def check_port_open(host: str, port: int, timeout: float = 2.0) -> Tuple[bool, str, str]:
    """Check whether a TCP port is accepting connections."""
    desc = f"Port {port} open on {host}"
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True, desc, ""
    except ConnectionRefusedError:
        return False, desc, f"Connection refused — is the server running? (port {port})"
    except socket.timeout:
        return False, desc, f"Timed out after {timeout}s — nothing listening on port {port}"
    except OSError as e:
        return False, desc, str(e)


def check_http_get(
    url: str,
    expected_status: int = 200,
    response_contains: Optional[str] = None,
    timeout: float = 5.0,
) -> Tuple[bool, str, str]:
    """Send a GET request and verify status + optional body text."""
    desc = f"GET {url}"
    if not _HAS_REQUESTS:
        return False, desc, "'requests' library not installed in supervisor env"
    try:
        resp = _req.get(url, timeout=timeout)
        if resp.status_code != expected_status:
            return False, desc, f"Expected HTTP {expected_status}, got {resp.status_code}"
        if response_contains and response_contains not in resp.text:
            return False, desc, (
                f"Response doesn't contain '{response_contains}'. "
                f"Got: {resp.text[:200]}"
            )
        return True, f"GET {url} → {resp.status_code}", ""
    except _req.exceptions.ConnectionError:
        return False, desc, "Connection refused — backend not running?"
    except _req.exceptions.Timeout:
        return False, desc, f"Request timed out after {timeout}s"
    except Exception as e:
        return False, desc, str(e)


def check_http_post(
    url: str,
    json_body: Any,
    expected_status: int = 200,
    response_contains: Optional[str] = None,
    timeout: float = 5.0,
) -> Tuple[bool, str, str]:
    """Send a POST request with a JSON body and verify the response."""
    desc = f"POST {url}"
    if not _HAS_REQUESTS:
        return False, desc, "'requests' library not installed in supervisor env"
    try:
        resp = _req.post(url, json=json_body, timeout=timeout)
        if resp.status_code != expected_status:
            return False, desc, (
                f"Expected HTTP {expected_status}, got {resp.status_code}. "
                f"Body: {resp.text[:200]}"
            )
        if response_contains and response_contains not in resp.text:
            return False, desc, (
                f"Response doesn't contain '{response_contains}'. "
                f"Got: {resp.text[:200]}"
            )
        return True, f"POST {url} → {resp.status_code}", ""
    except _req.exceptions.ConnectionError:
        return False, desc, "Connection refused — backend not running?"
    except _req.exceptions.Timeout:
        return False, desc, f"Request timed out after {timeout}s"
    except Exception as e:
        return False, desc, str(e)


def check_network_accessible(port: int, timeout: float = 2.0) -> Tuple[bool, str, str]:
    """
    Check if a port is accessible via the machine's LAN IP (not just localhost).
    This confirms the server was started with --host 0.0.0.0 (or equivalent).
    """
    try:
        lan_ip = socket.gethostbyname(socket.gethostname())
    except OSError as e:
        return False, f"Port {port} network-accessible", f"Could not resolve LAN IP: {e}"

    if lan_ip.startswith("127."):
        return False, f"Port {port} network-accessible", (
            "gethostname() resolved to loopback — can't determine LAN IP"
        )

    desc = f"Port {port} accessible at {lan_ip} (LAN)"
    try:
        with socket.create_connection((lan_ip, port), timeout=timeout):
            return True, desc, ""
    except ConnectionRefusedError:
        return False, desc, (
            f"Not reachable at {lan_ip}:{port}. "
            f"Start with --host 0.0.0.0 so teammates can reach your API."
        )
    except (socket.timeout, OSError) as e:
        return False, desc, str(e)
