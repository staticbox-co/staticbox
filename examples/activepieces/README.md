# StaticBox for Activepieces

After a deployment, run **StaticBox → Check a Page** on its preview URL. The action uses your StaticBox Chrome browser and returns the page title, HTTP status, console errors, failed requests, broken images, and layout findings.

## Install the piece

1. Download the [StaticBox piece archive](https://github.com/staticbox-co/staticbox/releases/download/activepieces-v0.1.0/staticbox-co-activepieces-0.1.0.tgz).
2. In an Activepieces instance with custom archive uploads enabled, open **Platform Admin → Catalogue → Pieces** and upload the archive. The piece supports Activepieces 0.94 or later.
3. [Start a StaticBox trial](https://staticbox.co/start?ref=activepieces_check) if you need a browser. Follow the [API key instructions](https://staticbox.co/docs#1-get-a-key-one-call) to create a key. Save the key in your StaticBox connection.
4. Add **Check a Page** to a flow and try `https://example.com/`. A successful check returns HTTP 200 and the title `Example Domain`.

Only run checks on pages you have permission to access. A check navigates the active tab in the connected browser. Use a separate StaticBox browser for workflows that should not share a tab.

## Build the archive

Run `npm ci` and `npm pack` from this directory.
