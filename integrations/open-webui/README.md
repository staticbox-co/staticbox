# Use StaticBox in Open WebUI

- [Give your model a browser](#give-your-model-a-browser): open and read pages, click, type, take screenshots, and work on sites you signed in to.
- [Check a staging deployment](#check-a-staging-deployment-in-open-webui): get the broken assets, console errors and a screenshot of a release.

## Give your model a browser

[staticbox_browser.py](staticbox_browser.py) is a Tool for Open WebUI 0.11.4 or newer. It runs a real Chrome in the cloud on a US home IP. The first 5 minutes need no API key, email or card.

1. As an admin, open **Workspace → Tools**. Press the arrow beside **+**, choose **Import from URL** and paste this address. Then press **Save & Create**:

```text
https://github.com/staticbox-co/staticbox/blob/main/integrations/open-webui/staticbox_browser.py
```

2. In a chat with a model that can call tools, open **+ → Tools** and turn on **StaticBox Browser**.
3. Send this message:

```text
Open https://news.ycombinator.com and give me the five top stories with their links.
```

A card with **Open my browser** appears in the chat. Open it to watch the browser live. Enter your email there to keep it free for 7 days, including 1 GB of browsing. After that it is $5 a month.

### Sites where you have an account

Ask for a page that needs a sign-in, for example "Open my GitHub notifications". The chat shows a button that opens the live browser. Sign in there and press **Done**, then tell the model to go on. Your password never passes through the chat or the model, and the browser stays signed in for next time.

### Use a StaticBox browser you already have

An email can hold one browser. If yours already has one, connect that one to the chat:

1. On [staticbox.co/box](https://staticbox.co/box), open the **☰** menu if you see it, choose **Connect agent**, press **Create the line to paste**, and copy the line.
2. In a new chat in Open WebUI, open **Controls → Valves** and choose **StaticBox Browser**.
3. Press **Default** beside **Api Key**, paste the line and press **Enter**. Open WebUI says "Valves updated".

### What the model can do

| Action | What it does |
|---|---|
| `open_page` | Open a page and get its text, links, buttons and fields |
| `read_page`, `list_page_elements` | Read the open page again as plain text, or with its buttons and fields |
| `click`, `type_text`, `scroll_down` | Use the page |
| `take_screenshot` | See the page, for models that accept images |
| `check_page` | Report console errors, failed requests, missing images and overflow |
| `ask_user_to_sign_in` | Show you the button that opens the live browser |

### Good to know

- Each Open WebUI user gets a separate browser. Its key is stored in a private file in Open WebUI's data folder, under `staticbox`.
- For a model with a small context, lower **max_page_characters** in the tool's Valves.
- The tool talks only to `https://staticbox.co`. It uses `httpx`, which Open WebUI already includes, so it does not run in the optional Tool Sandbox.

## Check a staging deployment in Open WebUI

Use the StaticBox Staging Checks connector to verify a release from a chat. It opens a fresh Chrome session and returns the page title and HTTP status, failed assets, broken images, console errors, layout overflow, and a screenshot.

### Connect once

1. Sign in to Open WebUI as an admin. Open **Admin Panel → Settings → Integrations**.
2. Under **Tools → Connectors**, choose **Add Connection → MCP**. Name it **StaticBox Staging Checks** and set the URL to `https://staticbox.co/staging/mcp`.
3. Select **OAuth 2.1**. Click **Register Client**, then **Save**. Keep the connection ID shown by Open WebUI.
4. In a chat with a model that supports tool calling, open **+ → Tools** and enable **StaticBox Staging Checks**. Approve access to your StaticBox account, or choose **Start a trial and connect**.

An admin can also reopen the saved connector and choose **Authorize OAuth**. Complete approval in the browser where you signed in to Open WebUI. [Open WebUI MCP setup](https://docs.openwebui.com/features/extensibility/mcp/)

### Run a sample check

Send this message with the connector enabled:

```text
Run staging_check_page with no arguments. Report the title and HTTP status, show failed assets, broken images, console errors and horizontal overflow, and include the screenshot if the chat supports it.
```

The built-in page is titled **Staging example** and returns HTTP 200. [StaticBox Staging Checks](https://staticbox.co/staging?ref=open_webui_staging)

### Check your next deployment

1. Ask the chat to run `staging_domain_setup` with the HTTPS origin of a staging site you control. Publish the returned TXT record in DNS or serve `value` as plain text at `file.url`. For a file, tell the chat to use `"verification":"file"` when calling `staging_check_page`.
2. Ask the chat to run `staging_check_page` with the final HTTPS page URL. Choose a page that works in a signed-out browser.
3. Review the status, failed assets, console errors, overflow, and screenshot before promoting the deployment.
