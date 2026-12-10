# Check a staging deployment in Open WebUI

Use the StaticBox Staging Checks connector to verify a release from a chat. It opens a fresh Chrome session and returns the page title and HTTP status, failed assets, broken images, console errors, layout overflow, and a screenshot.

## Connect once

1. Sign in to Open WebUI as an admin. Open **Admin Panel → Settings → Integrations**.
2. Under **Tools → Connectors**, choose **Add Connection → MCP**. Name it **StaticBox Staging Checks** and set the URL to `https://staticbox.co/staging/mcp`.
3. Select **OAuth 2.1**. Click **Register Client**, then **Save**. Keep the connection ID shown by Open WebUI.
4. In a chat with a model that supports tool calling, open **+ → Tools** and enable **StaticBox Staging Checks**. Approve access to your StaticBox account, or choose **Start a trial and connect**.

An admin can also reopen the saved connector and choose **Authorize OAuth**. Complete approval in the browser where you signed in to Open WebUI. [Open WebUI MCP setup](https://docs.openwebui.com/features/extensibility/mcp/)

## Run a sample check

Send this message with the connector enabled:

```text
Run staging_check_page with no arguments. Report the title and HTTP status, show failed assets, broken images, console errors and horizontal overflow, and include the screenshot if the chat supports it.
```

The built-in page is titled **Staging example** and returns HTTP 200. [StaticBox Staging Checks](https://staticbox.co/staging?ref=open_webui_staging)

## Check your next deployment

1. Ask the chat to run `staging_domain_setup` with the HTTPS origin of a staging site you control. Publish the returned TXT record in DNS or serve `value` as plain text at `file.url`. For a file, tell the chat to use `"verification":"file"` when calling `staging_check_page`.
2. Ask the chat to run `staging_check_page` with the final HTTPS page URL. Choose a page that works in a signed-out browser.
3. Review the status, failed assets, console errors, overflow, and screenshot before promoting the deployment.
