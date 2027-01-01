# Give Grok Bot a StaticBox browser

Add StaticBox to Grok Bot as a custom connector. Grok Bot then opens pages in a real Chrome in the cloud that keeps your logins between tasks, and you can watch or take over that browser from any device.

Tested in the Grok Bot desktop app on December 23, 2026.

## Set it up

1. Send this to Grok Bot:

   ```text
   Add the MCP server https://staticbox.co/mcp (call it "staticbox").
   ```

2. Press **Confirm** on the card that appears. A typed answer does not save the connector.
3. Press **Connect**, then **Continue**. A StaticBox page opens in your web browser. It says "Connect Cursor to StaticBox", because Grok Bot signs in through Cursor.
4. Press **Start my box**. No account, key or card needed. If you already have a box, press **Sign in** instead.

## Try it

Name StaticBox in the request, so that Grok Bot uses this browser and not its own:

```text
Use the StaticBox tools to open https://example.com and tell me the page title.
```

## Keep it

A new box runs free for five minutes. Grok Bot's answer includes a link where you add your email to keep the box free for seven days, no card. After that it is $5 a month if you want to go on.

## Use a key instead

If the sign-in page does not open, connect with a key:

1. [Start a free browser](https://staticbox.co/start?ref=grok_bot), or open [your box](https://staticbox.co/box).
2. Open the **☰** menu, choose **Connect agent**, then **Create the line to paste**, and copy it. Your key is the part that starts with `sb_`.
3. Send this to Grok Bot, with your key in place of `YOUR_KEY`, and press **Confirm** on the card:

   ```text
   Add a custom connector. Name: staticbox. URL: https://staticbox.co/mcp . Header Authorization with the value: Bearer YOUR_KEY . Then list its tools.
   ```

The key opens your browser, so send it only to your own bot. You can revoke it under **Connect agent** in your box.

## Remove it

In Grok Bot, open the apps button next to your name, press the number of connected apps, choose **staticbox** and press **Uninstall**.
