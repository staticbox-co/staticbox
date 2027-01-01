# StaticBox for Dify

Give your Dify agents and workflows a real Chrome browser. It runs in the cloud on a real US home address, keeps your logins between runs, and you can watch it live.

## Set up

1. Install StaticBox from the Dify Marketplace.
2. [Start a free browser](https://staticbox.co/start?ref=dify_marketplace) and enter your email to keep it for 7 days, no card needed. Without an email it stops after 5 minutes. After the 7 days it is $5 a month.
3. In the browser, open the menu, choose **Connect agent**, press **Create the line to paste** and copy it.
4. In Dify, open **Tools → StaticBox**, choose to authorize, and paste the line into **StaticBox browser API key**. The plugin finds the key in it.

## Tools

| Tool | What it does |
| --- | --- |
| Open page | Opens an address and returns the text, links, buttons and fields |
| Read page | Returns the plain text of the open page |
| List page elements | Returns the open page again with fresh refs |
| Click | Clicks a link, button or field |
| Type text | Types into a field and can press Enter |
| Scroll | Scrolls the page |
| Take screenshot | Returns a picture of the page as a file |
| Check page | Returns the HTTP status, counts of console errors, failed requests and broken images, and whether the page is wider than the screen |

**In an agent:** add the tools to an Agent app or an Agent node, then ask, for example: `Open https://news.ycombinator.com and give me the three top stories with their links.`

**In a workflow:** add **Open page** and connect its text to an LLM node. **Check page** after a deployment returns JSON. A healthy page has a status from 200 to 299, zero errors, and `layout_overflow` set to `false`.

## Sites that need an account

Open your browser at [staticbox.co/box](https://staticbox.co/box) and sign in to the site there. The agent works in the same browser, which keeps your logins. Passwords do not go through Dify.

## Who uses the browser

One API key is one browser. Everyone who can run an app with this connection uses that browser, including its sign-ins and the page that is open. For an app that other people can reach, connect a separate browser without personal accounts. Runs that overlap share the same page, so give parallel workflows their own browser.

## Requirements

Dify needs outbound HTTPS access to `staticbox.co`. Pages must be reachable from the public internet.

## Update from 0.1.1

Existing workflows keep working. **Check page** still checks the saved staging URL when it gets no address. `layout_overflow` is now `true` only when the page is wider than the screen.

[Source code](https://github.com/staticbox-co/staticbox/tree/main/integrations/dify) · [StaticBox API guide](https://staticbox.co/agents.md) · [Privacy](https://staticbox.co/privacy) · hello@staticbox.co
