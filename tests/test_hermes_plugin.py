import json
import unittest
from unittest.mock import patch

import httpx

from integrations import hermes


class HermesPluginTests(unittest.TestCase):
    def setUp(self):
        self.secret = patch.object(hermes, "get_secret", return_value="test-box-key").start()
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
        self.assertEqual(self.post.call_args.kwargs["headers"]["Authorization"], "Bearer test-box-key")
        self.assertFalse(self.post.call_args.kwargs["follow_redirects"])

    def test_list_tabs_only_lists(self):
        tabs = [{"url": "https://example.com/", "title": "Example Domain"}]
        self.post.return_value = httpx.Response(200, json={"tabs": tabs})

        self.assertEqual(json.loads(hermes.list_tabs({})), {"tabs": tabs})
        self.assertEqual(self.post.call_args.args, ("https://staticbox.co/api/browser/tabs",))
        self.assertEqual(self.post.call_args.kwargs["json"], {"action": "list"})

    def test_invalid_url_never_reaches_the_box(self):
        result = json.loads(hermes.check_page({"url": "file:///example.html"}))

        self.assertIn("error", result)
        self.post.assert_not_called()

    def test_missing_key_never_reaches_the_box(self):
        self.secret.return_value = None

        self.assertIn("STATICBOX_API_KEY", json.loads(hermes.list_tabs({}))["error"])
        self.post.assert_not_called()

    def test_expired_trial_reports_the_staticbox_pay_link(self):
        pay_url = "https://staticbox.co/pay/example"
        self.post.return_value = httpx.Response(402, json={"pay_url": pay_url})

        self.assertEqual(json.loads(hermes.list_tabs({}))["pay_url"], pay_url)

    def test_network_errors_omit_sensitive_details(self):
        self.post.side_effect = httpx.ConnectError("test-box-key")

        self.assertNotIn("test-box-key", hermes.list_tabs({}))
