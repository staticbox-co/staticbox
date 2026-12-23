import json
import re
from urllib.parse import urlsplit

import httpx
from agent.browser_provider import BrowserProvider
from agent.secret_scope import get_secret


HOST = "staticbox.co"
BASE = "https://" + HOST
KEY = "STATICBOX_API_KEY"
AGENT = "staticbox-hermes/0.2.0"
CONTINUE_FREE = (
    "The first 5 minutes of this StaticBox browser are over. Open https://staticbox.co/box in the web browser "
    "you created it with and enter your email to go on free for 7 days, no card needed. The API key stays the same."
)
RENEW = "The free or paid time of this StaticBox browser has ended. Open https://staticbox.co/box to keep it."


class StaticBoxError(RuntimeError):
    pass


def find_key():
    # "Connect agent" copies a whole sentence. The key is cut out of it.
    found = re.search(r"sb_[A-Za-z0-9_-]{32}", str(get_secret(KEY) or ""))
    if not found:
        raise StaticBoxError(f"Set {KEY} in the StaticBox plugin settings. The key starts with sb_.")
    return found.group(0)


def explain(status, content):
    """Says what to do next without repeating the private links an answer can carry."""
    try:
        answer = json.loads(content)
    except ValueError:
        answer = None
    answer = answer if isinstance(answer, dict) else {}
    kind = answer.get("error")
    if kind in ("registration_required", "claim_required"):
        return CONTINUE_FREE
    if status == 402:
        return RENEW
    if status == 401:
        return "StaticBox does not know this API key. Copy it again from https://staticbox.co/box, Connect agent."
    message = answer.get("message")
    if status == 422 and isinstance(message, str) and message:
        return "That did not work: " + re.sub(r"https?://staticbox\.co/\S+", "", message)[:400]
    return f"StaticBox returned HTTP {status}. Try again shortly."


def call(path, payload):
    try:
        response = httpx.post(
            BASE + path,
            headers={"Authorization": f"Bearer {find_key()}", "User-Agent": AGENT},
            json=payload,
            follow_redirects=False,
            timeout=90.0,
        )
    except httpx.RequestError:
        raise StaticBoxError("Could not reach StaticBox. Try again.") from None
    if not response.is_success:
        raise StaticBoxError(explain(response.status_code, response.content))
    try:
        return response.json()
    except ValueError:
        raise StaticBoxError("StaticBox returned an unreadable response. Try again.") from None


def answer(path, payload):
    try:
        return json.dumps(call(path, payload))
    except StaticBoxError as error:
        return json.dumps({"error": str(error)})


class StaticBoxBrowser(BrowserProvider):
    """The user's own StaticBox Chrome behind Hermes' built-in browser tools."""

    name = "staticbox"
    display_name = "StaticBox"

    def is_available(self):
        return bool(get_secret(KEY))

    def create_session(self, task_id):
        # Asking for the tabs wakes an idle browser and reports an ended trial in words.
        call("/api/browser/tabs", {"action": "list"})
        return {
            "session_name": "staticbox",
            "bb_session_id": "staticbox",
            "cdp_url": f"wss://{HOST}/cdp?key={find_key()}",
            "features": {"persistent": True},
        }

    def close_session(self, session_id):
        # The browser belongs to the user. Its tabs and sign-ins stay for the next session.
        return True

    def emergency_cleanup(self, session_id):
        return None

    def get_setup_schema(self):
        return {
            "name": self.display_name,
            "badge": "free trial",
            "tag": "Your own always-on Chrome that stays signed in. 7 days free, no card",
            "env_vars": [
                {
                    "key": KEY,
                    "prompt": "StaticBox API key (Connect agent in your box)",
                    "url": "https://staticbox.co/start?ref=hermes_plugin",
                }
            ],
        }


def check_page(args, **_context):
    url = args.get("url", "")
    if isinstance(url, str):
        try:
            parts = urlsplit(url)
        except ValueError:
            parts = None
        if parts and parts.scheme in {"http", "https"} and parts.hostname and parts.username is None:
            return answer("/api/browser/check_page", {"url": url})
    return json.dumps({"error": "Enter an HTTP or HTTPS page URL without embedded credentials."})


def list_tabs(_args, **_context):
    return answer("/api/browser/tabs", {"action": "list"})


def hand_over(args, **_context):
    note = args.get("note")
    note = note.strip()[:300] if isinstance(note, str) else ""
    if not note:
        return json.dumps({"error": "Say in one sentence what the person should do in the browser."})
    return answer("/api/browser/handoff", {"note": note})


TOOLS = (
    (
        "staticbox_check_page",
        "Check a page you operate or have permission to test in your StaticBox Chrome browser. Returns the HTTP status, page title, errors, and layout problems.",
        {"url": {"type": "string", "description": "Full HTTP or HTTPS URL of the page to check."}},
        check_page,
    ),
    (
        "staticbox_list_tabs",
        "List the open tabs in your existing StaticBox Chrome browser, including tabs from earlier runs.",
        {},
        list_tabs,
    ),
    (
        "staticbox_hand_over",
        "Get a private link that lets the user see and use the StaticBox browser for up to 60 minutes, for example to sign in to a site or enter a code. Give the link only to the user, then wait for them to say they are done.",
        {"note": {"type": "string", "description": "One sentence that tells the person what to do in the browser."}},
        hand_over,
    ),
)


def register(ctx):
    ctx.register_browser_provider(StaticBoxBrowser())
    for name, description, properties, handler in TOOLS:
        ctx.register_tool(
            name=name,
            toolset="staticbox",
            schema={
                "name": name,
                "description": description,
                "parameters": {
                    "type": "object",
                    "properties": properties,
                    "required": list(properties),
                    "additionalProperties": False,
                },
            },
            handler=handler,
            requires_env=[KEY],
            description=description,
        )
