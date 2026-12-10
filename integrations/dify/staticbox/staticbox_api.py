import http.client
import json
import re
from urllib.parse import urlsplit


def authorized_url(value: str) -> str:
    url = value.strip()
    if len(url) > 2048 or any(ord(char) <= 32 or char == "\\" for char in url):
        raise ValueError("Enter the public HTTPS URL of a staging page you manage.")
    try:
        parts = urlsplit(url)
        host = parts.hostname or ""
        valid = (
            parts.scheme == "https"
            and parts.netloc.lower() == host
            and not parts.fragment
            and re.fullmatch(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}", host)
            and not host.endswith((".local", ".internal", ".localhost", ".test", ".example", ".invalid"))
        )
    except ValueError:
        valid = False
    if not valid:
        raise ValueError("Enter the public HTTPS URL of a staging page you manage.")
    return url


def request(api_key: str, staging_url: str | None = None) -> dict:
    if not re.fullmatch(r"sb_[A-Za-z0-9_-]{12,}", api_key):
        raise ValueError("Enter a StaticBox browser API key.")
    check_page = staging_url is not None
    path = "/api/browser/check_page" if check_page else "/api/me"
    body = json.dumps({"url": staging_url, "screenshot": False}) if check_page else None
    connection = http.client.HTTPSConnection("staticbox.co", timeout=75 if check_page else 15)
    try:
        connection.request(
            "POST" if check_page else "GET",
            path,
            body,
            {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        )
        response = connection.getresponse()
        if response.status == 401:
            raise ValueError("StaticBox rejected the browser API key.")
        if response.status == 402:
            raise ValueError("Open your StaticBox dashboard to renew browser access.")
        if response.status != 200:
            raise ValueError(f"StaticBox returned HTTP {response.status}. Try the check again.")
        try:
            result = json.loads(response.read(131_073))
        except (UnicodeError, ValueError):
            raise ValueError("StaticBox returned an invalid response.") from None
    except (OSError, http.client.HTTPException):
        raise ValueError("StaticBox did not respond. Try again shortly.") from None
    finally:
        connection.close()
    if not isinstance(result, dict):
        raise ValueError("StaticBox returned an invalid response.")
    return result


def summarize(result: dict) -> dict:
    status = result.get("status")
    challenge = result.get("check")
    if type(status) is not int or (isinstance(challenge, dict) and not challenge.get("cleared")):
        raise ValueError("The staging page did not load.")
    return {
        "status": status,
        "console_errors": len(result.get("console_errors", [])),
        "failed_requests": len(result.get("bad_requests", [])),
        "broken_images": len(result.get("broken_images", [])),
        "layout_overflow": bool(result.get("widest_elements", []))
        or any("wider than the screen" in problem for problem in result.get("problems", [])),
    }
