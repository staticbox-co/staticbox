# Reuse a StaticBox tab from Puppeteer

> **Paused:** the direct connection for Playwright and Puppeteer (CDP) is not available right now, so the setup on this page does not work at the moment. Use [MCP](https://github.com/staticbox-co/staticbox#connect) or the [web API](https://github.com/staticbox-co/staticbox#rest-api) for now.

Open a page from one Puppeteer process and find the same tab in a second. Use this pattern when a deployment check or another browser job needs the tabs from an earlier run.

Run these commands in order from this directory, with Node.js 22.12 or later installed. No sign-up and no local browser needed.

```sh
npm install --no-save --package-lock=false --ignore-scripts puppeteer-core@26.1.0
node reconnect.mjs open
node reconnect.mjs resume
```

The first run starts a real Chrome in the cloud, free for 5 minutes, and prints a link where you can watch it. Add your email there to keep it free for 7 days, no card. After that it is $5 a month if you want to go on.

Both processes print:

```text
https://example.com/ | Example Domain
```

Puppeteer connects to hosted Chrome over CDP and sends the key in the Authorization header. `browser.disconnect()` leaves the tab in StaticBox. Close it in the [live browser](https://staticbox.co/box) when you are done. For your own checks, use a page you operate or have permission to test.

The key of your browser is saved in `~/.config/staticbox/key`, readable only by you. To use a box you already have, open it, choose **Connect agent** and put the key in the `STATICBOX_KEY` environment variable.
