# Give a Mastra agent a browser that keeps its logins

> **Paused:** the direct connection for Playwright and Puppeteer (CDP) is not available right now, so the setup on this page does not work at the moment. Use [MCP](https://github.com/staticbox-co/staticbox#connect) or the [web API](https://github.com/staticbox-co/staticbox#rest-api) for now.

Connect Mastra's `AgentBrowser` to StaticBox. Your agent then works in a real Chrome in the cloud that keeps its logins and open page between runs, on a home internet address. No browser to install on your server.

Tested with `@mastra/agent-browser` 0.8.1 and `@mastra/core` 1.91.0 on December 23, 2026.

## Set it up

1. [Start a free browser](https://staticbox.co/start?ref=mastra) with **Start free**. It runs for five minutes. To keep it free for seven days, type your email in the bar at the top, choose **Send code** and enter the code from the email. No card needed.
2. Open the **☰** menu, choose **Connect agent**, then **Create the line to paste**, and copy it. Your key is the part that starts with `sb_`.
3. Save the key as `STATICBOX_KEY` in the `.env` file of your Mastra project. Keep that file out of git.
4. Install the browser package:

   ```bash
   npm install @mastra/agent-browser
   ```

5. Create the browser in `src/mastra/browsers.ts`:

   ```typescript
   import { AgentBrowser } from '@mastra/agent-browser'

   export const browser = new AgentBrowser({
     cdpUrl: 'wss://staticbox.co/cdp',
     cdpHeaders: { Authorization: `Bearer ${process.env.STATICBOX_KEY}` },
   })
   ```

6. Pass it to your agent:

   ```typescript
   import { Agent } from '@mastra/core/agent'
   import { browser } from '../browsers'

   export const webAgent = new Agent({
     id: 'web-agent',
     name: 'Web Agent',
     instructions: 'Use the browser tools to open pages and complete tasks.',
     model: 'openai/gpt-5.1',
     browser,
   })
   ```

   Use any model your project already has a key for.

## Try it

Ask the agent:

```text
Open https://staticbox.co/demo-store and tell me which products are for sale.
```

Open [your box](https://staticbox.co/box) at the same time to watch, or to take over the mouse and keyboard.

## Sign in once

Sign in to a site yourself in [your box](https://staticbox.co/box). The agent finds the site signed in on its next run, so it never needs your password.

`browser.close()` ends the agent's connection. The page and the logins stay in your box.

## Keep it

With your email added, the box is free for seven days. After that it is $5 a month if you want to go on.

One box is one browser. Agents that share a key share its page, so run them one after another.
