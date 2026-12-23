# StaticBox for Dify privacy

Dify stores the StaticBox browser API key as a secret. The plugin sends the key in an authorization header to `staticbox.co` and to no other address.

When a tool runs, the plugin sends StaticBox what the tool needs: the address to open or check, the element to click, the text to type, or the distance to scroll. The StaticBox browser visits the page and loads its resources.

The plugin returns to Dify what the tool is for: the address, title and content of the open page, a screenshot, or the HTTP status and diagnostic counts of a check. If the browser is signed in to a site, this can include content from that account. Dify and the model provider you chose process these results.

The plugin does not write logs and does not keep a data store. The browser session and StaticBox service data are covered by the [StaticBox Privacy Policy](https://staticbox.co/privacy).
