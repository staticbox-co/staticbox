# StaticBox

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-staticbox-co-staticbox-d53b755c/badge.svg)](https://www.tensorblock.co/mcp/servers/github-staticbox-co-staticbox-d53b755c)

[![AllMCPs Verified](https://allmcps.com/api/badge/staticbox)](https://allmcps.com/mcp/staticbox?verify=1503435d-047d-46f1-b9f2-5d05fa44bbb4)
[![Glama MCP](https://img.shields.io/badge/Glama-MCP%20Listing-2563eb)](https://glama.ai/mcp/connectors/co.staticbox/browser)
[![StaticBox on AI Agents Listing](https://aiagentslisting.com/staticbox/badge.svg?claim=4661549ceeb387c180a9ebc7e12d40d3)](https://aiagentslisting.com/mcp/staticbox)

A real Chrome for your AI agent to test your own sites and work in accounts you are allowed to use. It keeps your logins, runs on a real US home (ISP) IP, and you can watch it live or take over at any time.

**[Start a 7-day free trial](https://staticbox.co/start?ref=github_readme_trial)**: your box opens in a few seconds. Add your email in the bar at the top within five minutes to keep it. No card needed. Then [give your agent its first page](#saved-your-box-give-your-agent-its-first-page). Or [try the live demo](https://staticbox.co/demo?ref=github_readme) with a practice store.

Looking at other hosted browsers? [Compare StaticBox with Browserbase](https://staticbox.co/vs/browserbase?ref=github_readme_compare): price, home IP and saved logins side by side.

![StaticBox](assets/og.png)

- **Real browser, real home IP.** Desktop Google Chrome on a real US home (ISP) IP, not a data centre.
- **Keeps your logins.** Cookies, saved passwords and 2FA codes live in the box. Your agent signs in with them without ever seeing a password.
- **Ready when your agent calls.** The box sleeps when idle and wakes in a few seconds with the same tabs and cookies.
- **You stay in the loop.** Watch live, take over for a step, then hand it back.
- **One call to start.** Try it as a 5-minute guest with no sign-up. Add your email for 7 days free, then $5/month.

## StaticBox or Browserbase?

| | StaticBox | Browserbase Developer |
| --- | --- | --- |
| Price | $5 a month | $20 a month |
| Browser hours | Not metered | 100, then $0.12 each |
| Home IP traffic | Included (trial: 1 GB) | 1 GB, then $12 per GB |
| Best for | One agent that keeps its logins | Many browsers at once |

[See the full comparison and start free](https://staticbox.co/vs/browserbase?ref=github_readme_compare). No card needed.

## Authorized use and safeguards

StaticBox is for sites you own, your staging and preview deployments, and accounts you are allowed to use. The [Terms](https://staticbox.co/terms) require this, and boxes used for abuse may be suspended.

- **You approve every client.** An MCP client connects only after you approve it on a StaticBox page in your own browser (OAuth with PKCE). Each connection gets its own key.
- **Agents never see your passwords.** Saved passwords and 2FA secrets are encrypted with AES-256-GCM. The agent asks the box to sign in, and the box fills the site's form itself. The API cannot read a saved password back.
- **A person stays in the loop.** Watch the browser live from a laptop or phone and take over any step. For steps a person should do, such as a payment, a consent screen or a puzzle, the agent sends a hand-off link with `browser_handoff`. Hand-off links open only the live view, expire within an hour and carry no account access.
- **One box per person.** Every account gets its own browser profile and process. Cookies, history and saved passwords are never shared between boxes.
- **Revoke access any time.** Each connected client is listed on your box's Connect agent page, with when it was last used. Revoke it and that connection ends right away: its access token stops working and its refresh token is rejected, so the client cannot reconnect without your approval.
- **Delete or cancel any time.** Delete saved logins from your box whenever you like, and cancel from Manage billing.

Security details: https://staticbox.co/security. Report a problem: security@staticbox.co.

## Saved your box? Give your agent its first page

Do this on the computer where your coding agent runs:

1. Open [your box](https://staticbox.co/box?ref=github_first_page). If you are asked to sign in, use the email you saved it with.
2. Press **Connect agent**, then **Create the line to paste**, then **Copy**. On a phone or a narrow window, press ☰ first.
3. Paste it into Claude Code, Codex, Cursor or another agent that can run commands. Add this under it and send both together:

   ```text
   Then open https://staticbox.co/demo-store in StaticBox, press Sign in (the demo login is filled in), leave the page open, and list the products.
   ```

4. Keep the box page open beside it. You see the store open and sign in, and your agent answers with six products. Next, ask for a page on your own site.

The copied text contains a key to your box, so paste it only into your own agent. If nothing happens in the box, reload the page and press **Connect agent** again: **Last used** under **Agent keys** shows when the agent last reached your box. If it says "never", create a new line and paste that one.

Claude and ChatGPT in the browser connect with a web address instead: follow the steps for [Claude.ai](#claudeai) or [ChatGPT](#chatgpt).

## Try a workflow

> **Paused:** the direct connection for Playwright and Puppeteer (CDP) is not available right now. Use MCP or the web API for now.
>
> The Playwright, Puppeteer, Playwright MCP and agent-browser rows below need it, and so do OpenClaw, Mastra and Hermes Agent.

| Goal | Start here |
| --- | --- |
| Check a page from a coding agent | [Run a live example and connect your agent](https://staticbox.co/claude-code?ref=github_workflows#first-check) |
| Use StaticBox from Python, or check a page with one `uvx` command | [Install the Python package](python/) |
| Pick up a browser tab in a new Playwright process | [Open a page and reconnect over CDP](examples/playwright/) |
| Pick up a browser tab in a new Puppeteer process | [Reconnect with Puppeteer](examples/puppeteer/) |
| Pick up a browser tab from another agent-browser session | [Install the StaticBox provider](https://github.com/staticbox-co/agent-browser-plugin-staticbox) |
| Keep the same tabs across Playwright MCP sessions | [Connect Microsoft Playwright MCP to StaticBox](examples/playwright-mcp/) |
| Check a deployed page from an Activepieces flow | [Install the StaticBox piece](examples/activepieces/) |
| Give Grok Bot a browser that keeps its logins | [Add the StaticBox connector](integrations/grok-bot/) |
| Give a Dify agent or workflow a browser, or check a staging page from it | [Install the StaticBox tool](integrations/dify/staticbox/) |
| Check a deployment from Flowise | [Import the StaticBox staging workflow](integrations/flowise/) |
| Give a model in Open WebUI its own browser | [Import the StaticBox Browser tool](integrations/open-webui/) |
| Check a staging deployment from an Open WebUI chat | [Connect StaticBox Staging Checks](integrations/open-webui/#check-a-staging-deployment-in-open-webui) |
| Smoke-test a deployment from a GitLab pipeline | [Add the StaticBox staging check](examples/gitlab/) |
| Smoke-test a deployment from CircleCI | [Add the StaticBox staging check](examples/circleci/) |
| Smoke-test a deployment from Bitbucket Pipelines | [Add the StaticBox staging check](examples/bitbucket/) |
| Verify the release marker on a Netlify Deploy Preview | [Add the Netlify build plugin](https://github.com/staticbox-co/staging-check-action/blob/main/NETLIFY.md) |
| Smoke-test a deployment from Azure Pipelines | [Add the StaticBox staging check](examples/azure-pipelines/) |
| Check the new commit after a Railway deploy | [Add the Railway staging workflow](examples/railway/) |
| Check the new commit on a Vercel preview | [Add the Vercel preview workflow](examples/vercel/) |
| Confirm a release marker from a Windmill flow | [Add the Windmill release check](examples/windmill/) |
| Check the deployed commit on an Expo Hosting preview | [Add the Expo preview workflow](examples/expo/) |
| Report a staging smoke check in Jenkins | [Add the Jenkins staging check](examples/jenkins/) |
| Give an n8n workflow or AI Agent a browser | [Install the n8n node](https://github.com/staticbox-co/n8n-nodes-staticbox) |
| Pause for a person and resume in the same Chrome tab | [Try a browser handoff](examples/handoff/) |
| Give Hermes Agent a browser that keeps its logins | [Install the StaticBox plugin](integrations/hermes/) |
| Use StaticBox as OpenClaw's own browser | [Set up the OpenClaw browser profile](integrations/openclaw/) |
| Give a Mastra agent a browser that keeps its logins | [Connect AgentBrowser to StaticBox](integrations/mastra/) |
| Give a Strands agent a browser that keeps its logins | [Connect Strands Agents over MCP](integrations/strands/) |
| Give an AnythingLLM agent a browser that keeps its logins | [Import the StaticBox Browser skill](integrations/anythingllm/) |
| Verify a staging deploy | [StaticBox Staging Check on GitHub Marketplace](https://github.com/marketplace/actions/staticbox-staging-check) |
| Check staging assets and layout | [Install StaticBox Staging Checks from Skills.sh](https://skills.sh/staticbox-co/staticbox/staticbox-staging-checks) |

## Connect

The MCP server is `https://staticbox.co/mcp` (Streamable HTTP). [Start your trial](https://staticbox.co/start?ref=github_readme_connect) and add your email first. Your client then opens an approval page: choose **Use my box**. If you choose **Start my box** there instead, the new box closes after five minutes unless you open https://staticbox.co in the same browser, choose **Open my box** and add your email.

| Client | Setup |
|---|---|
| Claude Code | `claude mcp add --scope user --transport http staticbox https://staticbox.co/mcp`, then in Claude Code type `/mcp`, pick staticbox, choose Authenticate. Then [paste the first prompt](https://staticbox.co/claude-code?ref=github_readme_first_prompt#first-prompt) and Claude replies with the page title |
| Claude Code plugin (skill + MCP) | `/plugin marketplace add staticbox-co/staticbox` then `/plugin install staticbox@staticbox`. Type `/mcp`, pick staticbox and choose Authenticate to start a guest box. If an install from another marketplace stops at `Host key verification failed`, run `claude update` and install again. |
| Claude.ai, Claude Desktop | [Connect StaticBox to Claude.ai](#claudeai) |
| Codex | `codex mcp add staticbox --url https://staticbox.co/mcp` |
| Codex plugin (skill + MCP) | `codex plugin marketplace add staticbox-co/staticbox` then `codex plugin add staticbox@staticbox`. Run `codex mcp login staticbox` to sign in, then start a new Codex session |
| Cursor | Add to `~/.cursor/mcp.json`: `{"mcpServers":{"staticbox":{"url":"https://staticbox.co/mcp"}}}` |
| OpenCode | [Connect StaticBox to OpenCode](#opencode) |
| Mistral Vibe | [Connect StaticBox to the Vibe CLI](#mistral-vibe) |
| Goose | [Connect StaticBox to the Goose CLI](#goose) |
| OpenHands | [Connect StaticBox to Agent Canvas](#openhands) |
| Hermes Agent | [Install the StaticBox plugin](integrations/hermes/) |
| OpenClaw | [Use StaticBox as OpenClaw's browser](integrations/openclaw/), or run `openclaw mcp add staticbox --url https://staticbox.co/mcp --transport streamable-http --auth oauth` then `openclaw mcp login staticbox` |
| OpenAmer | [Install the StaticBox plugin](https://github.com/staticbox-co/openamer-plugin-staticbox) |
| VS Code | [Install in VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522staticbox%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fstaticbox.co%252Fmcp%2522%257D) or [use the CLI](#vs-code) |
| GitHub Copilot CLI | [Install the StaticBox plugin](#github-copilot-cli) |
| Kiro | [Install in Kiro](https://kiro.dev/launch/mcp/add?name=staticbox&config=%7B%22url%22%3A%22https%3A%2F%2Fstaticbox.co%2Fmcp%22%2C%22disabled%22%3Afalse%2C%22autoApprove%22%3A%5B%5D%7D) or [add the StaticBox Power](#kiro) |
| Gemini CLI | `gemini extensions install https://github.com/staticbox-co/staticbox` |
| ChatGPT | [Connect StaticBox to ChatGPT](#chatgpt) |
| Any agent with a shell | `curl -fsSL https://staticbox.co/install.sh \| sh` installs the skill and a key for Claude Code, Codex and pi |
| Claude Code or Codex on Windows | Open your box on the Windows computer, press **Connect agent**, open **More ways to connect**, copy the line under **Set up Claude Code, Codex and pi** and run it in PowerShell. Then start a new conversation. |

Or paste this to your agent: **"Get your own browser from staticbox.co and connect to it, so you can open sites, click and type for me."** The agent sends you a link. Sign in there with a code from your email, press **Approve**, and it keeps using that browser. You can remove its access at any time.

For the [standalone Agent Skill](https://www.skills.sh/staticbox-co/staticbox/staticbox), run `npx skills add staticbox-co/staticbox --skill staticbox`. In a connected client, try “Open https://example.com in StaticBox and tell me its page title.”

The [Cursor plugin package](.cursor-plugin/plugin.json) bundles the same skill and StaticBox connection. To try the same workflow in Cursor, add the MCP connection above and run `npx skills add staticbox-co/staticbox --skill staticbox --agent cursor`. The plugin is free to install. Keeping a hosted StaticBox after its seven-day trial costs $5/month through StaticBox.

### Claude.ai

In your browser, on a computer:

1. Open [your box](https://staticbox.co/box?ref=github_first_page) and sign in with the email you saved it with. No box yet? [Start your trial](https://staticbox.co/start?ref=github_readme_connect) and add your email first.
2. In the same browser, open [claude.ai/plugins](https://claude.ai/plugins), press **Add**, then **Add custom connector**.
3. Paste `https://staticbox.co/mcp` as the server URL and press **Continue**, then **Add**. Leave the other settings as they are.
4. On the StaticBox page that opens, press **Use my box**. If it says **Start my box** instead, you are not signed in yet. Go back to step 1 first, so Claude gets the box you saved and not a new one.
5. Start a new chat and send this:

   ```text
   Open https://staticbox.co/demo-store in StaticBox, press Sign in (the demo login is filled in), leave the page open, and list the products.
   ```

Claude asks before each step in your box: press **Allow once** each time. You see the store open and sign in on your box page, and Claude answers with six products. The connector also works in Claude Desktop when you use the same Claude account.

No **Add custom connector** in the menu? Your plan or workspace may not offer it. Use Claude Code, Codex, Cursor or another agent that can run commands instead: [give your agent its first page](#saved-your-box-give-your-agent-its-first-page).

### ChatGPT

In your browser, on a computer:

1. Open [your box](https://staticbox.co/box?ref=github_first_page) and sign in with the email you saved it with. No box yet? [Start your trial](https://staticbox.co/start?ref=github_readme_connect) and add your email first.
2. In the same browser, open [chatgpt.com/plugins](https://chatgpt.com/plugins), press **Add**, then **Add custom MCP server**.
3. Type `StaticBox` as the name and paste `https://staticbox.co/mcp` as the server URL. Leave **OAuth** as it is, tick **I understand and want to continue** and press **Create as a plugin**.
4. Press **Continue to StaticBox**, then **Use my box**. If it says **Start my box** instead, you are not signed in yet. Go back to step 1 first, so ChatGPT gets the box you saved and not a new one.
5. Start a new chat and send this:

   ```text
   Open https://staticbox.co/demo-store in StaticBox, press Sign in (the demo login is filled in), leave the page open, and list the products.
   ```

You see the store open and sign in on your box page, and ChatGPT answers with six products. If it asks for permission on the way, allow it.

No **Add custom MCP server** in the menu? Your plan or workspace may not offer it. Use Claude Code, Codex, Cursor or another agent that can run commands instead: [give your agent its first page](#saved-your-box-give-your-agent-its-first-page).

### OpenClaw

> **Paused:** this setup needs the direct connection (CDP), which is not available right now. Use MCP or the web API for now.

Add StaticBox to `~/.openclaw/openclaw.json` as a remote browser profile. OpenClaw's built-in `browser` tool then opens, reads and clicks pages in your StaticBox.

```json5
{
  browser: {
    defaultProfile: "staticbox",
    profiles: {
      staticbox: {
        cdpUrl: "wss://staticbox.co/cdp?key=${STATICBOX_KEY}",
        attachOnly: true,
      },
    },
  },
  tools: {
    alsoAllow: ["browser"],
  },
}
```

The [OpenClaw guide](integrations/openclaw/) covers the key, a first check and the MCP connection.

### VS Code

Open the install link above and review the StaticBox server in VS Code. To add the server from a terminal, run:

```sh
code --add-mcp '{"name":"staticbox","type":"http","url":"https://staticbox.co/mcp"}'
```

Start the server from the MCP server list and approve the connection in your browser.

The [StaticBox VS Code extension](https://github.com/staticbox-co/staticbox/releases/tag/vscode-v0.1.0) adds the server and a **StaticBox: Start a Trial** command. Download the VSIX and use **Extensions: Install from VSIX**.

### GitHub Copilot CLI

Install the plugin to add the StaticBox browser connector and skill.

```sh
copilot plugin marketplace add staticbox-co/staticbox
copilot plugin install staticbox@staticbox
```

Open a Copilot session and ask it to open `https://example.com` in StaticBox. Approve the connection when your browser prompts you. To connect an existing box, sign in on the approval page.

### Kiro

For both the browser connector and the StaticBox skill, open **Powers → Add Custom Power → Import power from GitHub** and enter `https://github.com/staticbox-co/staticbox`.

In Kiro, ask “Use StaticBox to open https://example.com and tell me the page title.” When prompted, approve the StaticBox connection in your browser. Choose your existing box or start a seven-day trial.

### Mistral Vibe

Connect the StaticBox browser and add the skill to your Vibe project.

```sh
vibe mcp add staticbox --transport streamable-http --url https://staticbox.co/mcp
npx --yes skills@1.5.7 add staticbox-co/staticbox --skill staticbox --agent mistral-vibe --copy -y
```

Approve the connection in your browser. You can choose your existing box or [start a seven-day trial](https://staticbox.co/start?ref=mistral_vibe) first. Open Vibe in the project and ask “Use StaticBox to open https://example.com and tell me the page title.”

### Goose

Import StaticBox from its MCP Registry manifest with Goose 1.62.0 or later.

```sh
curl -fsSL https://raw.githubusercontent.com/staticbox-co/staticbox/main/server.json \
  | goose plugin import-server --remote 0 --yes -
goose session
```

Approve the connection when Goose opens your browser. You can [start a seven-day trial](https://staticbox.co/start?ref=goose) first and choose that box on the approval page. In Goose, try “Use StaticBox to open https://example.com and tell me the page title.”

### OpenHands

1. [Start a seven-day StaticBox trial](https://staticbox.co/start?ref=openhands), open **Connect**, and create an agent key.
2. In Agent Canvas, open **Customize > MCP Servers > Add custom server**. Choose **SHTTP**, name the server `staticbox`, and enter `https://staticbox.co/mcp`. Set **Authentication** to **Bearer token** and paste your StaticBox key into **API Key**.
3. Select **Test connection** and save the server. Start a new conversation and ask “Use StaticBox to open https://example.com and tell me the page title.”

To add the bundled skill, open **Customize > Plugins > Add plugin** on a local backend. Enter `https://github.com/staticbox-co/staticbox` as the source and select **Install**. The same repository loads as an [Agent Plugins package](https://docs.openhands.dev/overview/agent-plugins) in OpenHands SDK 1.49.2 and later.

### OpenCode

In an OpenCode 2 project, add the remote server and sign in through your browser.

```sh
opencode mcp add staticbox --url https://staticbox.co/mcp
opencode mcp auth staticbox
```

In OpenCode 1, add this to your project's `opencode.json`, keeping any existing settings, then run `opencode mcp auth staticbox`.

```json
{
  "mcp": {
    "staticbox": {
      "type": "remote",
      "url": "https://staticbox.co/mcp",
      "enabled": true
    }
  }
}
```

Choose your existing box on the approval page or start a seven-day trial. You can also [open your trial in a browser first](https://staticbox.co/start?ref=opencode_guide) and connect that same box. In OpenCode, try “Use StaticBox to open https://example.com and tell me the page title.”

## Tools

`browser_navigate`, `browser_read`, `browser_snapshot`, `browser_click`, `browser_type`, `browser_press`, `browser_select`, `browser_upload`, `browser_scroll`, `browser_wait`, `browser_tabs`, `browser_screenshot`, `browser_back`, `browser_forward`, `browser_reload`, `browser_evaluate`, `browser_captcha`, `browser_check_page`, `browser_network`, `browser_console`, `browser_viewport`, `browser_logins`, `browser_login`, `browser_otp`, `browser_sessions`, `browser_handoff`, `browser_handoff_status`, `browser_status`, `browser_stop`, `browser_pay`.

## REST API

Import the [StaticBox Postman collection](examples/postman/staticbox.postman_collection.json) to start a trial, check the plan, and open an example page. The authenticated requests use a local Postman Vault secret named `staticbox-api-key`.

**Register an agent.** Its owner approves it once, and the agent keeps its own key:

```bash
# 1. Register. Give the owner the say_to_human text from the answer: it holds the approval link
curl -s -X POST https://staticbox.co/api/agent/register \
  -H 'Content-Type: application/json' -d '{"agent_name":"My agent"}'

# 2. After the owner presses Approve, collect the key with device_code from the first answer
curl -s -X POST https://staticbox.co/api/agent/token \
  -H 'Content-Type: application/json' -d '{"device_code":"d_..."}'
```

The approval link works for 15 minutes. The second call answers `202` until the owner decides, and gives the key once.

**Or start at once** with a five-minute guest box:

```bash
# A box and a key, no sign-up
curl -s -X POST https://staticbox.co/api/start

# Save api_key from the reply. Reuse it: another start call creates a different, empty box
mkdir -p ~/.config/staticbox
(umask 077; echo 'sb_...' > ~/.config/staticbox/key)

# Open a page and get an accessibility snapshot with refs to click and type into
STATICBOX_KEY=$(cat ~/.config/staticbox/key)
curl -s -X POST https://staticbox.co/api/browser/navigate \
  -H "Authorization: Bearer $STATICBOX_KEY" -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com"}'
```

Full reference for agents: https://staticbox.co/agents.md. The direct connection for Playwright and Puppeteer (CDP) is paused for now.

## Staging checks in GitHub Actions

Install [StaticBox Staging Check from GitHub Marketplace](https://github.com/marketplace/actions/staticbox-staging-check) to verify that your staging deployment renders the expected release marker in a hosted Chrome browser. The action uses a StaticBox you control and works with a saved staging session.

## Come back to your box

On another phone or computer, open [staticbox.co/signin](https://staticbox.co/signin), enter the email you saved your box with, and type the 6-digit code we send you. The same box opens, with its pages and saved logins.

If the page looks narrow on your computer, close StaticBox on your phone. The page then switches to full width.

The **$5/month** button is at the top of the box on every device.

## Pricing

7 days free with no card. Then $5/month per box: your human pays by card, or an agent with an x402 wallet pays in USDC on Base.

- **Add a card during the trial:** $0 that day. The first $5 is charged when the 7 days end, then $5 every month until you cancel. The payment page shows the exact date before you save the card.
- **Never add a card:** the box pauses when the trial ends and nothing is charged. Its cookies and saved logins stay, and it switches back on when you start the plan.

To upgrade, [open your box](https://staticbox.co/box) and choose the **$5/month** button at the top.

## Links

- Website: https://staticbox.co/demo?ref=github_readme
- Glama MCP listing: https://glama.ai/mcp/connectors/co.staticbox/browser (browse tools and test online with [MCP Inspector](https://glama.ai/mcp/inspector))
- Agent guide: https://staticbox.co/agents.md
- llms.txt: https://staticbox.co/llms.txt
- Security: https://staticbox.co/security
- Privacy: https://staticbox.co/privacy
- Terms: https://staticbox.co/terms
- Support: hello@staticbox.co

This repository holds the public setup files for the MCP registry, Codex, Claude Code, Agent Skills, and Gemini CLI. The service runs at staticbox.co.
