# StaticBox for Dify privacy

Dify stores the StaticBox browser API key as a secret. The plugin sends the key in an authorization header to `staticbox.co`. The staging URL saved in the Dify connection is sent to StaticBox when a check runs. The StaticBox browser visits the page and loads its resources. Use URLs you are authorized to check and keep secrets out of the URL.

The plugin returns the HTTP status, diagnostic counts, and a layout-overflow flag to Dify. It requests the check without a screenshot and does not return screenshot data, page text, console text, request URLs, or the API key. The plugin does not write logs or maintain a separate data store. The browser session and StaticBox service data are covered by the [StaticBox Privacy Policy](https://staticbox.co/privacy).
