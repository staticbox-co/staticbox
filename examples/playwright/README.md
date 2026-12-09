# Reconnect to the same Chrome tab with Playwright

Open Example Domain from one Python process and find the same tab from a second. This is useful when one test run prepares a browser and the next run picks up its tabs.

Use a [StaticBox trial](https://staticbox.co/start?ref=github_playwright_recipe) or your existing box. Copy its API key into the `STATICBOX_KEY` environment variable in the terminal where you will run the example.

Install Playwright and run the two commands in order from this directory.

```sh
python -m pip install playwright
python reconnect.py open
python reconnect.py resume
```

Both commands print the same URL and title.

```text
https://example.com/ | Example Domain
```

Playwright connects to the existing cloud Chrome through CDP. Each process disconnects when it exits, so the cloud tab is still open after the example. Close it in the [live browser](https://staticbox.co) when you are done. The API key travels only in the Authorization header to StaticBox.
