# Connect Playwright MCP to StaticBox

> **Paused:** the direct connection for Playwright and Puppeteer (CDP) is not available right now, so the setup on this page does not work at the moment. Use [MCP](https://github.com/staticbox-co/staticbox#connect) or the [web API](https://github.com/staticbox-co/staticbox#rest-api) for now.

Keep Microsoft's Playwright MCP tools and attach them to the same hosted Chrome across coding sessions. One agent can open a test page, then another can pick up its tab.

With Node.js 22 or later installed, start a browser from this directory. No sign-up needed.

```sh
sh run.sh start
```

This starts a real Chrome in the cloud, free for 5 minutes, and prints a link where you can watch it. Add your email there to keep it free for 7 days, no card. After that it is $5 a month if you want to go on.

Add this stdio server to your client's MCP configuration. Replace the example path with the absolute path to the script in this directory.

```json
{
  "mcpServers": {
    "playwright-staticbox": {
      "command": "sh",
      "args": ["/absolute/path/to/staticbox/examples/playwright-mcp/run.sh"]
    }
  }
}
```

In the client, use `browser_navigate` to open `https://example.com/`. Then disconnect or restart the MCP server and call `browser_tabs` with `{"action":"list"}`. The existing tab should show `Example Domain`.

The key of your browser is saved in `~/.config/staticbox/key`, readable only by you. To use a box you already have, open it, choose **Connect agent** and give your MCP client the key as the private environment variable `STATICBOX_KEY`.

The script uses Playwright MCP 0.0.86, sends the key in the Authorization header to StaticBox, and leaves tabs open on disconnect. Close tabs you finish with through `browser_tabs` or the [StaticBox live viewer](https://staticbox.co/box). If the tools stop answering, run `sh run.sh start` again: it says whether the free time is over and gives your link.
