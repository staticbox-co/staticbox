"""A real Chrome that stays signed in, for Python agents. https://staticbox.co"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

__version__ = "0.1.0"
__all__ = ["Box", "StaticBoxError", "__version__"]

BASE = "https://staticbox.co"
TAG = "pypi_package"
KEY = re.compile(r"sb_[\w-]{32}")


class StaticBoxError(Exception):
    """The box could not do it. `link` is set when a person has to open a page to go on."""

    def __init__(self, message, status=0, kind=None, link=None):
        super().__init__(f"{message}\n{link}" if link and link not in message else message)
        self.status = status
        self.kind = kind
        self.link = link


class Box:
    """One hosted Chrome with its own profile and a fixed US home IP address.

    The key comes from `key`, then the STATICBOX_KEY variable, then ~/.config/staticbox/key.
    With none of them, the first call starts a free box and saves its key in that file.
    """

    def __init__(self, key=None):
        self._path = Path.home() / ".config" / "staticbox" / "key"
        self._given = key or os.environ.get("STATICBOX_KEY")
        self._told = False

    @property
    def key(self):
        if self._given:
            found = KEY.search(self._given)
            if not found:
                raise StaticBoxError("This is not a StaticBox key. A key starts with sb_.")
            return found.group(0)
        if self._path.exists():
            found = KEY.search(self._path.read_text())
            if found:
                return found.group(0)
        return self._start()

    def call(self, action, **fields):
        """Run one browser action, such as call("press", key="Enter"). See https://staticbox.co/agents.md"""
        return self._request("POST", "/api/browser/" + action, fields, self.key)

    def open(self, url):
        """Open a page. Returns its url, title and a snapshot in which every link, button and field has a ref."""
        return self.call("navigate", url=url)

    def snapshot(self):
        return self.call("snapshot")

    def read(self, url=None):
        """The text of a page, or of the open page when no url is given."""
        return self.call("read", **({"url": url} if url else {}))["content"]

    def click(self, ref):
        return self.call("click", ref=ref)

    def type(self, ref, value, submit=False):
        return self.call("type", ref=ref, value=value, submit=submit)

    def check(self, url):
        """Open a page and report console errors, failed requests, broken images and content wider than the screen."""
        return self.call("check_page", url=url)

    def screenshot(self, path=None, full_page=False):
        """JPEG bytes of the open page. Also written to `path` when given."""
        picture = self.call("screenshot", full_page=full_page)
        if path:
            Path(path).write_bytes(picture)
        return picture

    def ask_human(self, note):
        """A private link to the live browser, for a sign-in or another step a person should do. Valid for 60 minutes."""
        return self.call("handoff", note=note)["view_url"]

    def human_done(self):
        return bool(self._request("GET", "/api/browser/handoff", None, self.key).get("done"))

    def cdp_url(self):
        """A CDP address for Playwright, Browser Use or any other CDP client. Works once, within a minute."""
        answer = self._request("POST", "/api/cdp/ticket", {}, self.key)
        self._tell(answer)
        return answer["url"]

    def connect(self, playwright):
        """The box as a Playwright browser. Works with the sync and the async API (await the result)."""
        return playwright.chromium.connect_over_cdp(self.cdp_url())

    def me(self):
        """Plan, trial days left and exit IP. The answer can hold private links, so do not publish it."""
        return self._request("GET", "/api/me", None, self.key)

    def _start(self):
        answer = self._request("POST", "/api/start?ref=" + TAG, {}, None)
        folder = self._path.parent
        folder.mkdir(parents=True, exist_ok=True, mode=0o700)
        handle = os.open(self._path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(handle, "w") as file:
            file.write(answer["api_key"] + "\n")
        print(
            "StaticBox: your browser is running, free for 5 minutes.\n"
            "Watch it live, and add your email to keep it free for 7 days (no card, then $5 a month if you want to go on):\n"
            f"{answer['claim_url']}",
            file=sys.stderr,
        )
        self._told = True
        return answer["api_key"]

    def _tell(self, answer):
        words = answer.get("say_to_human") if isinstance(answer, dict) else None
        if words and not self._told:
            self._told = True
            print("StaticBox: " + words, file=sys.stderr)

    def _request(self, method, path, fields, key):
        headers = {"User-Agent": "staticbox-python/" + __version__, "Content-Type": "application/json"}
        if key:
            headers["Authorization"] = "Bearer " + key
        body = None if fields is None else json.dumps(fields).encode()
        # Only starting a box is repeated: a second click or key press could send a form twice.
        tries = 2 if path.startswith("/api/start") else 1
        while True:
            tries -= 1
            request = urllib.request.Request(BASE + path, body, headers, method=method)
            try:
                with urllib.request.urlopen(request, timeout=100) as answer:
                    kind, data = answer.headers.get_content_type(), answer.read()
                return data if kind.startswith("image/") else json.loads(data)
            except urllib.error.HTTPError as error:
                if error.code >= 500 and tries:
                    time.sleep(2)
                    continue
                raise self._problem(error.code, error.read()) from None
            except (urllib.error.URLError, TimeoutError) as error:
                raise StaticBoxError(f"StaticBox did not answer: {getattr(error, 'reason', error)}") from None

    def _problem(self, status, body):
        try:
            data = json.loads(body)
        except ValueError:
            data = {}
        kind = data.get("error")
        if status == 401:
            where = "in STATICBOX_KEY" if self._given else f"in {self._path}"
            return StaticBoxError(f"StaticBox does not know the key {where}. Remove it to start a new free box.", 401, kind)
        if kind in ("registration_required", "claim_required"):
            return StaticBoxError(
                "The 5 guest minutes are over. Add your email to keep this browser free for 7 days, no card:",
                status, kind, data.get("claim_url"),
            )
        if kind == "payment_required":
            return StaticBoxError(
                "The free time is used up. The browser and its sign-ins are still there. Keep it for $5 a month:",
                status, kind, data.get("pay_url"),
            )
        return StaticBoxError(data.get("message") or f"StaticBox answered with error {status}.", status, kind)
