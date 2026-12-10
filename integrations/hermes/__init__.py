import json
from urllib.parse import urlsplit

import httpx
from agent.secret_scope import get_secret


BASE = "https://staticbox.co"
KEY = "STATICBOX_API_KEY"


def request_box(path, payload):
    key = get_secret(KEY)
    if not key:
        return json.dumps({"error": f"Set {KEY} in the StaticBox plugin settings."})

    try:
        response = httpx.post(
            BASE + path,
            headers={"Authorization": f"Bearer {key}"},
            json=payload,
            follow_redirects=False,
            timeout=90.0,
        )
    except httpx.RequestError:
        return json.dumps({"error": "Could not reach StaticBox. Try again."})

    if response.status_code == 401:
        return json.dumps({"error": "StaticBox rejected this key. Check the key in plugin settings."})
    if response.status_code == 402:
        result = {"error": "This box's trial or paid time has ended."}
        try:
            body = response.json()
        except ValueError:
            body = None
        pay_url = body.get("pay_url") if isinstance(body, dict) else None
        if isinstance(pay_url, str) and pay_url.startswith(BASE + "/pay/"):
            result["pay_url"] = pay_url
        return json.dumps(result)
    if not response.is_success:
        return json.dumps({"error": f"StaticBox returned HTTP {response.status_code}."})
    try:
        return json.dumps(response.json())
    except ValueError:
        return json.dumps({"error": "StaticBox returned an unreadable response. Try again."})


def check_page(args, **_context):
    url = args.get("url", "")
    if isinstance(url, str):
        try:
            parts = urlsplit(url)
        except ValueError:
            parts = None
        if parts and parts.scheme in {"http", "https"} and parts.hostname and parts.username is None:
            return request_box("/api/browser/check_page", {"url": url})
    return json.dumps({"error": "Enter an HTTP or HTTPS page URL without embedded credentials."})


def list_tabs(_args, **_context):
    return request_box("/api/browser/tabs", {"action": "list"})


def register(ctx):
    check_description = "Check a page you operate or have permission to test in your StaticBox Chrome browser. Returns the HTTP status, page title, errors, and layout problems."
    tabs_description = "List the open tabs in your existing StaticBox Chrome browser, including tabs from earlier runs."
    ctx.register_tool(
        name="staticbox_check_page",
        toolset="staticbox",
        schema={
            "name": "staticbox_check_page",
            "description": check_description,
            "parameters": {
                "type": "object",
                "properties": {"url": {"type": "string", "description": "Full HTTP or HTTPS URL of the page to check."}},
                "required": ["url"],
                "additionalProperties": False,
            },
        },
        handler=check_page,
        requires_env=[KEY],
        description=check_description,
    )
    ctx.register_tool(
        name="staticbox_list_tabs",
        toolset="staticbox",
        schema={
            "name": "staticbox_list_tabs",
            "description": tabs_description,
            "parameters": {"type": "object", "properties": {}, "additionalProperties": False},
        },
        handler=list_tabs,
        requires_env=[KEY],
        description=tabs_description,
    )
