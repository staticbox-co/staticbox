# StaticBox Browser for AnythingLLM

Gives your AnythingLLM agent a real Chrome browser that keeps its logins. You sign in to a site once, and the agent works in that same browser the next time.

The browser runs in the cloud on a real US home IP, so there is nothing to install on your computer or server.

## What your agent can do

- Open a page and read it, including pages behind a login
- Click links and buttons, fill in fields and submit forms
- Send you a private sign-in link when a site needs your login. You sign in there on your phone or computer, and the password stays out of the chat

## Setup

1. Import [StaticBox Browser](https://hub.anythingllm.com/i/agent-skill/Qc4CQXX1O2eOCnsqqyID) from the AnythingLLM Community Hub and switch it on under **Agent Skills**. Import ID: `allm-community-id:agent-skill:Qc4CQXX1O2eOCnsqqyID`
2. In a Docker install, set `COMMUNITY_HUB_BUNDLE_DOWNLOADS_ENABLED=allow_all` first, or copy this folder to `plugins/agent-skills/staticbox-browser` in your AnythingLLM storage.
3. Leave **STATICBOX_KEY** empty to start a free browser on first use. The agent then gives you a link to keep it. If you already have a StaticBox, paste its key from **Connect agent** at [staticbox.co](https://staticbox.co/?ref=anythingllm_guide).

## Try it

~~~
@agent Open staticbox.co/demo-store in the browser, sign in with the username and password already filled in, and list the products with prices.
~~~

~~~
@agent Log in to my supplier portal at portal.example.com
~~~

After you sign in, ask for the work itself:

~~~
@agent Open the orders page on my supplier portal and list the orders from this week.
~~~

## Price

A new browser runs free for 5 minutes with no account. Add your email and it is free for 7 days, no card. After that it is $5 a month.

## Good to know

- Everyone who can use this skill in your AnythingLLM shares the browser and its logins.
- When the skill starts a free browser, it saves the key in its own folder. Paste the key of another StaticBox in the settings to switch.

[StaticBox](https://staticbox.co/?ref=anythingllm_guide) | [All browser commands](https://staticbox.co/agents.md) | hello@staticbox.co
