# Connect Playwright MCP to StaticBox

Keep Microsoft's Playwright MCP tools and attach them to the same hosted Chrome across coding sessions. One agent can open a test page, then another can pick up its tab.

Start a [StaticBox trial](https://staticbox.co/start?ref=playwright_mcp_setup) or use an existing box. Install Node.js 22 or later and make the box's API key available to your MCP client as the private environment variable `STATICBOX_KEY`.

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

If your client launches MCP servers with a filtered environment, allow it to pass `STATICBOX_KEY` to this server. Keep the key in your client's private environment settings or launch the client from the shell where you set it.

In the client, use `browser_navigate` to open `https://example.com/`. Then disconnect or restart the MCP server and call `browser_tabs` with `{"action":"list"}`. The existing tab should show `Example Domain`.

The script uses Playwright MCP 0.0.86, sends the key in the Authorization header to StaticBox, and leaves tabs open on disconnect. Close tabs you finish with through `browser_tabs` or the [StaticBox live viewer](https://staticbox.co/).
