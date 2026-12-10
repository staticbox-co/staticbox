# Reuse a StaticBox tab from Puppeteer

Open a page from one Puppeteer process and find the same tab in a second. Use this pattern when a deployment check or another browser job needs the tabs from an earlier run.

[Start a seven-day trial](https://staticbox.co/start?ref=puppeteer_reconnect) or use your existing box. In the box, choose **Connect agent** to create an API key and provide it through the private `STATICBOX_KEY` environment variable.

From this directory, with Node.js 22.12 or later installed:

```sh
npm install --no-save --package-lock=false --ignore-scripts puppeteer-core@26.1.0
node reconnect.mjs open
node reconnect.mjs resume
```

Both processes print:

```text
https://example.com/ | Example Domain
```

Puppeteer connects to hosted Chrome over CDP and sends the key in the Authorization header. `browser.disconnect()` leaves the tab in StaticBox. Close it in the [live browser](https://staticbox.co/app) when you are done. For your own checks, use a page you operate or have permission to test.
