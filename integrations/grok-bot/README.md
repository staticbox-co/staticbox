# Give Grok Bot a StaticBox browser

Add StaticBox to Grok Bot as a custom connector. Grok Bot then opens pages in a real Chrome in the cloud that stays signed in between tasks, and you can watch or take over that browser from any device.

Tested in the Grok Bot desktop app on December 23, 2026.

## Set it up

1. [Start a free browser](https://staticbox.co/start?ref=grok_bot). It runs for five minutes right away and for seven days once you add your email in the bar at the top. No card needed. After that it is $5 a month if you want to go on.
2. In the browser, open the **☰** menu, choose **Connect agent**, then **Create the line to paste**, and copy it. Your key is the part that starts with `sb_`.
3. Send this to Grok Bot, with your key in place of `YOUR_KEY`:

   ```text
   Add a custom connector. Name: StaticBox. URL: https://staticbox.co/mcp . Header Authorization with the value: Bearer YOUR_KEY . Then list its tools.
   ```

4. Grok Bot shows a card, **Add custom connector "StaticBox"?** Press **Confirm** on the card. A typed answer does not save the connector.

Grok Bot answers with the browser tools, such as `browser_navigate`, `browser_read` and `browser_click`.

## Try it

Name StaticBox in the request, so that Grok Bot uses this browser and not its own:

```text
Use the StaticBox tools to open https://example.com and tell me the page title.
```

Keep [your box](https://staticbox.co/box) open beside the chat to see the page load.

## Remove it

Open the apps button next to your name, press the number of connected apps, choose **StaticBox** and press **Uninstall**. The key opens your browser, so send it only to your own bot. You can revoke it under **Connect agent** in your box.
