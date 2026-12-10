# StaticBox for Hermes Agent

Check a deployment from real Chrome, then find the same browser tabs again in a later Hermes session. StaticBox reports the page title, HTTP status, console errors, failed requests, broken images, and layout overflow.

## Install and connect

Requires Hermes Agent 1.0.0 or later. [Start a StaticBox trial](https://staticbox.co/start?ref=hermes_plugin) or open your existing box. In the box, choose **Connect agent** and create an API key.

```sh
hermes plugins install 'staticbox-co/staticbox#integrations/hermes' --enable
hermes plugins config staticbox
```

Paste the key into the **StaticBox API key** field. Start a new Hermes session and ask:

> Use StaticBox to check `https://example.com/` and report the HTTP status, title, and any page problems.

In a later session, ask Hermes to list the open StaticBox tabs. Look for **Example Domain**. Use a dedicated box for staging checks if other people or agents are using your regular browser. Run checks on pages you operate or have permission to test.

## Access and cost

- The page check opens the URL in the current StaticBox tab. The tab list can wake an idle box and returns its open tab titles and URLs to Hermes.
- The plugin gets its API key from Hermes and sends it as a bearer token to the StaticBox HTTPS API. Website requests run in StaticBox Chrome. The plugin uses no local shell commands, browser processes, file access, or telemetry.
- StaticBox is free for seven days with no card required. Keeping a box after the trial costs $5 per month. If the trial expires, the plugin can return the box's private payment link.

[StaticBox docs](https://staticbox.co/docs) · [Service terms](https://staticbox.co/terms) · [Privacy](https://staticbox.co/privacy)
