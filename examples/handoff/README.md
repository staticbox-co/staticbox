# Pause for a person and resume in the same Chrome tab

Use a handoff when someone needs to review a page or perform an interactive step. The agent shares a live view, stops sending browser commands, and waits for the person to choose **Done, hand back**. Chrome keeps the same page open.

## Try it on a staging example

[Start a free trial](https://staticbox.co/start?ref=peerpush_handoff) and connect StaticBox to your [MCP client](../../README.md#connect). Ask your agent to run this walkthrough:

```text
Open https://staticbox.co/staging/demo in StaticBox. Call browser_handoff with the note “Confirm the staging example is visible, then press Done.” Send me the live view link and wait. When I tell you I pressed Done, call browser_handoff_status. Only when done is true, inspect the current tab and report its page title.
```

Open the private link, confirm the page, and press **Done, hand back**. A chat session can check the status on your next turn. A workflow with a polling loop can check the status on its own. Resume on the current tab so you keep any changes the person made. The MCP handoff link lasts one hour.

For a REST integration, create the handoff with `POST /api/browser/handoff` and check `GET /api/browser/handoff` for `done: true`. [REST API guide](https://staticbox.co/agents.md)
