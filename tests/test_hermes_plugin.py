import json
import unittest
from unittest.mock import patch

import httpx

from integrations import hermes

TEST_KEY = "sb_" + "a" * 32


class HermesPluginTests(unittest.TestCase):
    def setUp(self):
        self.secret = patch.object(hermes, "get_secret", return_value=TEST_KEY).start()
        self.post = patch.object(hermes.httpx, "post").start()
        self.addCleanup(patch.stopall)

    def test_check_uses_the_box_and_returns_page_facts(self):
        self.post.return_value = httpx.Response(
            200, json={"status": 200, "title": "Example Domain", "problems": []}
        )
        result = json.loads(hermes.check_page({"url": "https://example.com/"}))

        self.assertEqual(result, {"status": 200, "title": "Example Domain", "problems": []})
        self.assertEqual(self.post.call_args.args, ("https://staticbox.co/api/browser/check_page",))
        self.assertEqual(self.post.call_args.kwargs["json"], {"url": "https://example.com/"})
        self.assertEqual(self.post.call_args.kwargs["headers"]["Authorization"], f"Bearer {TEST_KEY}")
        self.assertFalse(self.post.call_args.kwargs["follow_redirects"])

    def test_list_tabs_only_lists(self):
        tabs = [{"url": "https://example.com/", "title": "Example Domain"}]
        self.post.return_value = httpx.Response(200, json={"tabs": tabs})

        self.assertEqual(json.loads(hermes.list_tabs({})), {"tabs": tabs})
        self.assertEqual(self.post.call_args.args, ("https://staticbox.co/api/browser/tabs",))
        self.assertEqual(self.post.call_args.kwargs["json"], {"action": "list"})

    def test_hand_over_needs_a_note_and_returns_the_link(self):
        self.assertIn("error", json.loads(hermes.hand_over({"note": " "})))
        self.post.assert_not_called()

        self.post.return_value = httpx.Response(200, json={"view_url": "https://staticbox.co/v/example"})
        result = json.loads(hermes.hand_over({"note": "Sign in, then press Done."}))

        self.assertEqual(result["view_url"], "https://staticbox.co/v/example")
        self.assertEqual(self.post.call_args.args, ("https://staticbox.co/api/browser/handoff",))
        self.assertEqual(self.post.call_args.kwargs["json"], {"note": "Sign in, then press Done."})

    def test_invalid_url_never_reaches_the_box(self):
        result = json.loads(hermes.check_page({"url": "file:///example.html"}))

        self.assertIn("error", result)
        self.post.assert_not_called()

    def test_missing_key_never_reaches_the_box(self):
        self.secret.return_value = None

        self.assertIn("STATICBOX_API_KEY", json.loads(hermes.list_tabs({}))["error"])
        self.post.assert_not_called()

    def test_key_is_found_in_the_line_connect_agent_copies(self):
        self.secret.return_value = f"Use my browser. Key: {TEST_KEY} Guide: https://staticbox.co/agents.md"
        self.post.return_value = httpx.Response(200, json={"tabs": []})

        hermes.list_tabs({})
        self.assertEqual(self.post.call_args.kwargs["headers"]["Authorization"], f"Bearer {TEST_KEY}")

    def test_end_of_the_free_time_says_how_to_go_on_without_private_links(self):
        for status, kind, text in (
            (403, "registration_required", hermes.CONTINUE_FREE),
            (402, "claim_required", hermes.CONTINUE_FREE),
            (402, "payment_required", hermes.RENEW),
        ):
            with self.subTest(kind=kind):
                self.post.return_value = httpx.Response(status, json={
                    "error": kind,
                    "claim_url": "https://staticbox.co/claim?t=private",
                    "pay_url": "https://staticbox.co/pay/private",
                })
                self.assertEqual(json.loads(hermes.list_tabs({})), {"error": text})

    def test_network_errors_omit_sensitive_details(self):
        self.post.side_effect = httpx.ConnectError(TEST_KEY)

        self.assertNotIn(TEST_KEY, hermes.list_tabs({}))


class BrowserProviderTests(unittest.TestCase):
    def setUp(self):
        self.secret = patch.object(hermes, "get_secret", return_value=TEST_KEY).start()
        self.post = patch.object(hermes.httpx, "post").start()
        self.addCleanup(patch.stopall)
        self.browser = hermes.StaticBoxBrowser()

    def test_session_is_the_users_own_browser(self):
        self.post.return_value = httpx.Response(200, json={"tabs": []})
        session = self.browser.create_session("task")

        self.assertEqual(session["cdp_url"], f"wss://staticbox.co/cdp?key={TEST_KEY}")
        self.assertTrue({"session_name", "bb_session_id", "features"} <= session.keys())

    def test_closing_a_session_leaves_the_browser_alone(self):
        self.assertTrue(self.browser.close_session("staticbox"))
        self.browser.emergency_cleanup("staticbox")
        self.post.assert_not_called()

    def test_ended_free_time_is_named_as_the_reason(self):
        self.post.return_value = httpx.Response(403, json={"error": "registration_required"})

        with self.assertRaisesRegex(RuntimeError, "go on free for 7 days"):
            self.browser.create_session("task")

    def test_availability_makes_no_request(self):
        self.assertTrue(self.browser.is_available())
        self.secret.return_value = ""
        self.assertFalse(self.browser.is_available())
        self.post.assert_not_called()
