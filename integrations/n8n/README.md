# StaticBox for n8n

The node lives in its own repository and on npm: [staticbox-co/n8n-nodes-staticbox](https://github.com/staticbox-co/n8n-nodes-staticbox).

In n8n, open a workflow, press **+** and search for `StaticBox`. Select it and press **Install node**. This works on n8n Cloud and in self-hosted n8n, and needs an owner or admin account.

If the search does not show StaticBox, install it from npm. This works in self-hosted n8n only: open **Settings > Community nodes > Install** and enter:

```
@staticbox/n8n-nodes-staticbox
```

n8n 3 installs community nodes from npm only when the server runs with `N8N_UNVERIFIED_PACKAGES_ENABLED=true`. Without it, n8n says that the package is not vetted for installation. Set it and restart n8n.

It opens, reads, clicks, types, scrolls, takes screenshots and checks pages, and works as a tool of an AI Agent. The [guide](https://github.com/staticbox-co/n8n-nodes-staticbox#connect) shows how to connect your browser.

If you installed version 0.1.0 from a file, install the new package and choose StaticBox again in your workflow. Your credential needs the same key.
