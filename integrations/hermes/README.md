# StaticBox for Hermes Agent

> **Paused:** the direct connection for Playwright and Puppeteer (CDP) is not available right now, so the setup on this page does not work at the moment. Use [MCP](https://github.com/staticbox-co/staticbox#connect) or the [web API](https://github.com/staticbox-co/staticbox#rest-api) for now.

Give Hermes' built-in browser tools a real Chrome that keeps your logins and is ready when Hermes calls. Tabs, cookies and logins are still there in the next Hermes session, and you can watch or take over the same browser from any device.

Tested with Hermes Agent 1.0.8.

## Set it up

1. [Start a free browser](https://staticbox.co/start?ref=hermes_plugin). It runs for five minutes right away and for seven days once you add your email in the bar at the top. No card needed.
2. In the browser, open the **☰** menu, choose **Connect agent**, then **Create the line to paste**, and copy it. The plugin finds the key in that line.
3. Install the plugin and paste the line as the **StaticBox API key**:

   ```sh
   hermes plugins install 'staticbox-co/staticbox#integrations/hermes' --enable
   hermes plugins config staticbox
   ```

4. Make it Hermes' browser: run `hermes tools`, open **Browser Automation** and choose **StaticBox**. Or set it in `config.yaml`:

   ```yaml
   browser:
     cloud_provider: staticbox
   ```

5. Start a new Hermes session and ask:

   > Open https://staticbox.co/demo-store/products in the browser, add the cheapest product to the cart and tell me the cart count.

## Sign in once

Ask Hermes to open a site that needs a login and to hand the browser over to you. It answers with a private link that works for 60 minutes. Sign in there, choose **Done, hand back**, and Hermes goes on in the signed-in browser. The login is still there next time.

## What the plugin adds

| | |
| --- | --- |
| **StaticBox** under Browser Automation | Hermes' own browser tools run in your StaticBox Chrome |
| `staticbox_hand_over` | A private link for you to see and use the browser |
| `staticbox_check_page` | HTTP status, title, console errors, failed requests, broken images and layout overflow of a page |
| `staticbox_list_tabs` | The tabs that are open now, including tabs from earlier sessions |

All Hermes sessions share the one browser, and closing a session leaves its tabs open. Use a separate StaticBox if several agents work at the same time.

After a few minutes without work the browser sleeps, and it wakes up at the next step with its tabs and logins. Hermes then starts on a blank tab. Ask it to switch to the tab it had open.

## When Hermes uses its local browser instead

Hermes switches to its local browser if StaticBox does not answer. Ask it to list the StaticBox tabs to see why. After the first five minutes, open [your box](https://staticbox.co/box) in the web browser you created it with and enter your email. The key stays the same.

## Access and cost

- The plugin reads `STATICBOX_API_KEY` through Hermes and sends it only to `staticbox.co`: as a bearer token for the tools and in the encrypted browser connection address. Pages load in StaticBox Chrome.
- It runs no shell commands or local browsers, reads and writes no files and sends no telemetry.
- StaticBox is free for seven days with no card. After that a browser costs $5 per month.

[StaticBox docs](https://staticbox.co/docs) · [Service terms](https://staticbox.co/terms) · [Privacy](https://staticbox.co/privacy)
