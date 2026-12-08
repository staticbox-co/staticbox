# Installing StaticBox

StaticBox is a remote MCP server. Nothing to install or build.

1. Add the server with the URL `https://staticbox.co/mcp` (transport: Streamable HTTP).
2. On first use the client opens a StaticBox page; the person approves it once. No email or card.
3. Clients that cannot sign in: call `POST https://staticbox.co/api/start` for a key, then use `https://staticbox.co/mcp/<key>` as the server URL.

Example config:

```json
{
  "mcpServers": {
    "staticbox": { "url": "https://staticbox.co/mcp" }
  }
}
```

Check it works: call `browser_navigate` with `{"url":"https://staticbox.co/check"}`; the page reports how websites see the visit.
