import json
import unittest

from staticbox_api import CONTINUE_FREE, RENEW, StaticBoxError, as_text, explain, find_key, page_text, public_url, summarize

KEY = "sb_" + "a" * 32


class PublicUrlTest(unittest.TestCase):
    def test_accepts_public_pages(self):
        self.assertEqual(public_url("https://staging.example.com/products?preview=1"), "https://staging.example.com/products?preview=1")
        self.assertEqual(public_url(" example.com/a "), "https://example.com/a")
        self.assertEqual(public_url("https://example.com/docs#setup"), "https://example.com/docs#setup")

    def test_rejects_addresses_that_are_not_public_pages(self):
        for url in (None, "", "https://localhost", "https://127.0.0.1", "https://name:password@example.com",
                    "https://example.com:8443", "https://intranet.local", "file:///etc/passwd", "javascript:alert(1)",
                    "https://exa mple.com"):
            with self.subTest(url=url), self.assertRaises(StaticBoxError):
                public_url(url)


class KeyTest(unittest.TestCase):
    def test_finds_the_key_in_the_line_connect_agent_copies(self):
        self.assertEqual(find_key(f"Use my browser. Key: {KEY} Guide: https://staticbox.co/agents.md"), KEY)

    def test_rejects_a_missing_or_short_key(self):
        for value in (None, "", "sb_short", "sk-something"):
            with self.subTest(value=value), self.assertRaises(StaticBoxError):
                find_key(value)


class ErrorTest(unittest.TestCase):
    def test_says_how_to_go_on_and_keeps_private_links_out(self):
        for status, kind, text in ((403, "registration_required", CONTINUE_FREE), (402, "claim_required", CONTINUE_FREE), (402, "payment_required", RENEW)):
            answer = {"error": kind, "claim_url": "https://staticbox.co/claim?t=private", "pay_url": "https://staticbox.co/pay?t=private"}
            self.assertEqual(explain(status, json.dumps(answer).encode()), text)
        message = explain(422, b'{"error":"action_failed","message":"Look at https://staticbox.co/view?t=private now"}')
        self.assertNotIn("private", message)

    def test_explains_an_old_ref_and_survives_other_answers(self):
        self.assertIn("List page elements", explain(422, b'{"message":"locator aria-ref=e9 not found"}'))
        self.assertIn("List page elements", explain(422, b'{"message":"not clickable: take a new snapshot and use a current ref."}'))
        self.assertIn("502", explain(502, b"<html>bad gateway"))
        self.assertIn("500", explain(500, b"[]"))


class PageTest(unittest.TestCase):
    def test_cuts_long_pages_and_says_so(self):
        page = page_text({"url": "https://example.com/", "title": "A", "snapshot": "x" * 5000}, 2000)
        self.assertEqual((len(page["page"]), page["cut"]), (2000, True))
        self.assertIn("The page goes on", as_text(page))
        self.assertFalse(page_text({"text": "short"}, None)["cut"])


class CheckTest(unittest.TestCase):
    REPORT = {"url": "https://example.com", "status": 200, "console_errors": ["private page content"], "bad_requests": [],
              "broken_images": [], "widest_elements": ["div#marketing"], "problems": ["1 console error(s)"]}

    def test_returns_only_counts_and_status(self):
        self.assertEqual(summarize(self.REPORT), {"status": 200, "console_errors": 1, "failed_requests": 0, "broken_images": 0, "layout_overflow": False})

    def test_reports_a_page_wider_than_the_screen(self):
        self.assertTrue(summarize({**self.REPORT, "problems": ["page is 40px wider than the screen"]})["layout_overflow"])

    def test_does_not_treat_a_challenge_as_a_loaded_page(self):
        with self.assertRaisesRegex(StaticBoxError, "did not load"):
            summarize({"status": 200, "check": {"cleared": False}})


if __name__ == "__main__":
    unittest.main()
