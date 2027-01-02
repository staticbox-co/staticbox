# Reconnect to the same Chrome tab with Playwright

> **Paused:** the direct connection for Playwright and Puppeteer (CDP) is not available right now, so the setup on this page does not work at the moment. Use [MCP](https://github.com/staticbox-co/staticbox#connect) or the [web API](https://github.com/staticbox-co/staticbox#rest-api) for now.

Open Example Domain from one Python process and find the same tab from a second. This is useful when one test run prepares a browser and the next run picks up its tabs.

Run these commands in order from this directory. No sign-up and no local browser needed.

```sh
python -m pip install "staticbox[playwright]"
python reconnect.py open
python reconnect.py resume
```

The first run starts a real Chrome in the cloud, free for 5 minutes, and prints a link where you can watch it. Add your email there to keep it free for 7 days, no card. After that it is $5 a month if you want to go on.

Both commands print the same URL and title.

```text
https://example.com/ | Example Domain
```

Each process disconnects when it exits, so the cloud tab is still open after the example. The next run finds it because the key of your browser is saved in `~/.config/staticbox/key`, readable only by you. To use a box you already have, open it, choose **Connect agent** and put the key in the `STATICBOX_KEY` environment variable.

[More about the Python package](../../python/README.md)
