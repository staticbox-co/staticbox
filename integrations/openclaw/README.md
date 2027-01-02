# StaticBox for OpenClaw

> **Paused:** the direct connection for Playwright and Puppeteer (CDP) is not available right now, so the setup on this page does not work at the moment. Use [MCP](https://github.com/staticbox-co/staticbox#connect) or the [web API](https://github.com/staticbox-co/staticbox#rest-api) for now.

Give OpenClaw's built-in `browser` tool a hosted Chrome that keeps its tabs, cookies and sign-ins. OpenClaw connects to StaticBox as a [remote browser profile](https://docs.openclaw.ai/tools/browser/remote), so its own open, snapshot, click, type and screenshot actions run in your box.

Tested with OpenClaw 2026.12.17.

## Use StaticBox as OpenClaw's browser

1. [Start a StaticBox trial](https://staticbox.co/start?ref=openclaw_guide) with **Start free**. A new box closes after five minutes unless you add your email: type it in the bar at the top of the box, choose **Send code**, enter the 6-digit code from the email and choose **Verify**. The bar then shows the date your free week ends. If you already have a box, open it instead.

2. In the box, open the **☰** menu at the top right and choose **Connect agent**, then **Staging pipeline**. Choose **Create pipeline key** and copy the key.

3. On the machine that runs the OpenClaw Gateway, add the key to `~/.openclaw/.env`:

   ```sh
   STATICBOX_KEY=sb_your_key
   ```

4. Merge this into `~/.openclaw/openclaw.json`. If you already have a `tools.alsoAllow` list, add `"browser"` to it.

   ```json5
   {
     browser: {
       defaultProfile: "staticbox",
       profiles: {
         staticbox: {
           cdpUrl: "wss://staticbox.co/cdp?key=${STATICBOX_KEY}",
           attachOnly: true,
         },
       },
     },
     tools: {
       alsoAllow: ["browser"],
     },
   }
   ```

   Keep `attachOnly: true`. It gives a sleeping box time to wake up when OpenClaw connects.

5. Restart the Gateway, then open a page:

   ```sh
   openclaw gateway restart
   openclaw browser --browser-profile staticbox open https://example.com
   openclaw browser --browser-profile staticbox snapshot
   ```

   The snapshot lists the page text and a **Learn more** link.

6. Ask your agent:

   > Use the browser tool to open https://example.com and tell me the page title and where the Learn more link goes.

   It replies with **Example Domain** and the link address.

Your tabs and cookies stay in the box after `openclaw browser stop`, a Gateway restart, or the box going to sleep. Open the box in your own browser to watch the agent or sign in to a site yourself.

## Or add the StaticBox tools over MCP

This route needs no API key. It adds StaticBox's own tools, including saved logins, 2FA codes and a link for handing a step to a person.

First [start a StaticBox trial](https://staticbox.co/start?ref=openclaw_guide_mcp) and add your email as in step 1 above, or sign in to your existing box. Then run:

```sh
openclaw mcp add staticbox --url https://staticbox.co/mcp --transport streamable-http --auth oauth
openclaw mcp login staticbox
```

Open the printed link in the same browser and choose **Use my box**. When the page says **You're connected**, ask OpenClaw:

> Use StaticBox to open https://example.com and tell me the page title.

If you chose **Start my box** on the approval page instead, that box closes after five minutes. To keep it, open https://staticbox.co in the same browser, choose **Open my box** and add your email in the bar at the top.

If your browser is on a different machine from the Gateway, copy the full address of the page that did not load and finish with:

```sh
openclaw mcp login staticbox --callback-url '<address>'
```

With both routes set up, the agent can pick either one. Name the one you want in your request, or turn the MCP tools off with `openclaw mcp configure staticbox --disable`.

## If something fails

| Message | Fix |
| --- | --- |
| `Remote CDP for profile "staticbox" is not reachable` | Check that the profile has `attachOnly: true` and that `STATICBOX_KEY` is in `~/.openclaw/.env`, then restart the Gateway. If both are right, open your box in your own browser: the trial may have ended. |
| The agent has no browser tool | Add `"browser"` to `tools.alsoAllow`. |
| `oauth: unauthenticated` in `openclaw mcp status --verbose` | Run `openclaw mcp login staticbox` again. |

## Access and cost

- The API key gives full control of your box. Keep it in `.env` and out of shared config files. You can revoke it under **Connect agent**.
- Use StaticBox on sites you run and in accounts you are allowed to use.
- StaticBox is free for seven days with no card. After that it costs $5 per month.

[StaticBox docs](https://staticbox.co/docs) · [OpenClaw browser docs](https://docs.openclaw.ai/tools/browser) · [Service terms](https://staticbox.co/terms)
