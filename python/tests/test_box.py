import io
import json
import os
import stat
import sys
import urllib.error
import urllib.request
from email.message import Message

import pytest

from staticbox import Box, StaticBoxError
from staticbox.cli import main

KEY = "sb_" + "a" * 32


class Answer(io.BytesIO):
    def __init__(self, body, kind="application/json"):
        super().__init__(body if isinstance(body, bytes) else json.dumps(body).encode())
        self.headers = Message()
        self.headers["Content-Type"] = kind


@pytest.fixture
def web(monkeypatch, tmp_path):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.delenv("STATICBOX_KEY", raising=False)
    calls, answers = [], []

    def urlopen(request, timeout):
        calls.append(request)
        answer = answers.pop(0)
        if isinstance(answer, tuple):
            raise urllib.error.HTTPError(request.full_url, answer[0], "", Message(), io.BytesIO(json.dumps(answer[1]).encode()))
        return answer

    monkeypatch.setattr(urllib.request, "urlopen", urlopen)
    monkeypatch.setattr("time.sleep", lambda seconds: None)
    return calls, answers


def test_first_call_starts_a_box_and_saves_a_private_key(web, tmp_path, capsys):
    calls, answers = web
    answers += [(503, {}), Answer({"api_key": KEY, "claim_url": "https://staticbox.co/claim/x"}), Answer({"title": "Example"})]
    assert Box().open("https://example.com")["title"] == "Example"
    file = tmp_path / ".config/staticbox/key"
    assert file.read_text() == KEY + "\n"
    if os.name == "posix":
        assert stat.S_IMODE(file.stat().st_mode) == 0o600
    assert calls[2].get_header("Authorization") == "Bearer " + KEY
    printed = capsys.readouterr()
    assert "https://staticbox.co/claim/x" in printed.err and KEY not in printed.err + printed.out
    answers.append(Answer({"title": "Again"}))
    Box().open("https://example.com")
    assert len(calls) == 4


def test_key_is_cut_out_of_a_pasted_line(monkeypatch, web):
    monkeypatch.setenv("STATICBOX_KEY", f"Use StaticBox with the key {KEY}. Then")
    assert Box().key == KEY
    with pytest.raises(StaticBoxError):
        Box("nonsense").key


def test_actions_are_never_repeated(web):
    calls, answers = web
    answers.append((502, {"message": "busy"}))
    with pytest.raises(StaticBoxError, match="busy"):
        Box(KEY).click("e1")
    assert len(calls) == 1


@pytest.mark.parametrize("status,kind,field", [(403, "registration_required", "claim_url"), (402, "claim_required", "claim_url"), (402, "payment_required", "pay_url")])
def test_free_time_over_gives_the_link(web, status, kind, field):
    web[1].append((status, {"error": kind, field: "https://staticbox.co/go"}))
    with pytest.raises(StaticBoxError) as error:
        Box(KEY).read()
    assert error.value.link == "https://staticbox.co/go" and "https://staticbox.co/go" in str(error.value)


def test_check_exit_codes(web, monkeypatch, capsys):
    monkeypatch.setenv("STATICBOX_KEY", KEY)
    good = {"status": 200, "title": "Shop", "url": "https://a.test/", "problems": ["none found automatically: look at the screenshot"]}
    bad = dict(good, problems=["1 failed or 4xx/5xx request(s)"], bad_requests=["404 https://a.test/x.js"])
    web[1].extend([Answer(good), Answer(bad), (402, {"error": "payment_required", "pay_url": "https://p"})])
    assert main(["check", "https://a.test/"]) == 0
    assert main(["check", "https://a.test/"]) == 1
    assert "404 https://a.test/x.js" in capsys.readouterr().out
    assert main(["check", "https://a.test/"]) == 2


def test_screenshot_writes_the_picture(web, tmp_path):
    web[1].append(Answer(b"\xff\xd8jpeg", "image/jpeg"))
    assert Box(KEY).screenshot(tmp_path / "p.jpg") == b"\xff\xd8jpeg"
    assert (tmp_path / "p.jpg").read_bytes() == b"\xff\xd8jpeg"


@pytest.mark.parametrize("encoding", ["cp1252", "cp936"])
@pytest.mark.parametrize("command", ["check", "read"])
def test_captured_windows_output_does_not_stop_on_a_sign(web, monkeypatch, encoding, command):
    monkeypatch.setenv("STATICBOX_KEY", KEY)
    out = io.TextIOWrapper(io.BytesIO(), encoding=encoding)
    monkeypatch.setattr(sys, "stdout", out)
    web[1].append(Answer({"status": 200, "title": "Paid \u2713 \U0001f389", "url": "https://a.test/", "problems": [], "content": "Paid \u2713 \U0001f389"}))
    assert main([command, "https://a.test/"]) == 0
    out.flush()
    assert rb"Paid \u2713 \U0001f389" in out.buffer.getvalue()


def test_captured_windows_output_keeps_chinese_text(web, monkeypatch):
    monkeypatch.setenv("STATICBOX_KEY", KEY)
    out = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")
    monkeypatch.setattr(sys, "stdout", out)
    web[1].append(Answer({"status": 200, "title": "", "url": "https://a.test/", "content": "\u4ef7\u683c 5"}))
    assert main(["read", "https://a.test/"]) == 0
    out.flush()
    assert rb"\u4ef7\u683c 5" in out.buffer.getvalue()
