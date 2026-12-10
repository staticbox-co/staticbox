# StaticBox for Dify

Run a browser smoke test after a deployment. The Check staging page tool reports the HTTP status, counts of console errors, failed requests, and broken images, and whether the page overflows horizontally.

1. In a self-hosted Dify workspace, open **Plugins → Install Plugin → Local Package** and upload the [StaticBox package](https://github.com/staticbox-co/staticbox/releases/download/dify-v0.1.0/staticbox-0.1.0.difypkg).
2. [Create a StaticBox browser](https://staticbox.co/start?ref=dify_marketplace) and copy its browser API key.
3. In Dify, open **Tools → StaticBox**. Enter the key and the public HTTPS URL of a staging page you manage. Use `https://example.com/` for a first run.
4. In your workflow, add **StaticBox → Check staging page** after the deployment trigger. The tool checks the URL saved in the connection. Use a separate connection for each staging URL.
5. Read the tool's JSON output. A healthy run normally has a status from 200 to 299, zero errors, and `layout_overflow` set to `false`.

Dify needs outbound HTTPS access to `staticbox.co`. The staging page must be reachable from the StaticBox browser. Use a dedicated browser for staging checks if it shares access with other workflows.

[Source code](https://github.com/staticbox-co/staticbox/tree/main/integrations/dify) · [StaticBox API guide](https://staticbox.co/agents.md) · [Privacy](https://staticbox.co/privacy)
