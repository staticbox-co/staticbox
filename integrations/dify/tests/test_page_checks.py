import unittest

from staticbox_api import authorized_url, summarize


class StagingPageTest(unittest.TestCase):
    def test_accepts_a_configured_https_page(self):
        self.assertEqual(
            authorized_url("https://staging.example.com/products?preview=1"),
            "https://staging.example.com/products?preview=1",
        )

    def test_rejects_non_public_https_targets(self):
        for url in (
            "http://example.com",
            "https://localhost",
            "https://127.0.0.1",
            "https://name:password@example.com",
            "https://example.com:8443",
            "https://intranet.local",
            "https://example.com/path#secret",
        ):
            with self.subTest(url=url), self.assertRaises(ValueError):
                authorized_url(url)

    def test_only_returns_diagnostic_counts_and_status(self):
        self.assertEqual(
            summarize({
                "url": "https://example.com",
                "status": 200,
                "console_errors": ["possible private page content"],
                "bad_requests": [],
                "broken_images": [],
                "widest_elements": ["div#marketing"],
                "image": "screenshot bytes",
            }),
            {
                "status": 200,
                "console_errors": 1,
                "failed_requests": 0,
                "broken_images": 0,
                "layout_overflow": True,
            },
        )

    def test_does_not_treat_a_challenge_as_a_successful_page(self):
        with self.assertRaisesRegex(ValueError, "page did not load"):
            summarize({"status": 200, "check": {"cleared": False}})
