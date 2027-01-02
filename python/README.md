# staticbox

> **Paused:** `cdp_url()` and the Playwright extra are not available right now. The `staticbox check` command does not use them and keeps working.

A real Chrome for your Python scripts and agents. It runs in the cloud, keeps your logins between runs, and uses a real US home IP address. You can watch it live and take over at any time.

```sh
uvx staticbox check https://your-preview.example.com
```

This opens the page in real Chrome and lists console errors, failed requests, broken images and content wider than the screen. The exit code is 1 when something is broken, so it works as a step in CI.

No sign-up to try it: the first command starts a free browser and prints a link where you can watch it. It runs for 5 minutes. Add your email there to keep it free for 7 days, no card. After that it is $5 a month if you want to go on. [See the live demo](https://staticbox.co/demo?ref=pypi_package).

## Use it from Python

```sh
pip install staticbox
```

```python
from staticbox import Box

box = Box()
page = box.open("https://staticbox.co/demo-store")
print(page["snapshot"])
```

`open` returns a snapshot in which every link, button and field has a ref. Use the ref to act on it, such as `box.type("e31", "running shoes", submit=True)`.

| Call | What it does |
| --- | --- |
| `box.open(url)` | opens a page and returns its title and snapshot |
| `box.snapshot()` | the page as it is now |
| `box.type(ref, text, submit=False)` | fills a field, and presses Enter with `submit=True` |
| `box.click(ref)` | clicks |
| `box.read()` | the text of the page |
| `box.screenshot("page.jpg")` | a picture of the page |
| `box.ask_human(note)` | a private link for a step a person should do |

## With Playwright

```sh
pip install "staticbox[playwright]"
```

```python
from playwright.sync_api import sync_playwright
from staticbox import Box

with sync_playwright() as p:
    browser = Box().connect(p)
    page = browser.contexts[0].pages[0]
    page.goto("https://example.com")
    print(page.title())
```

There is no local browser to install. When the script ends, the tabs, cookies and sign-ins stay in the box for the next run. In async code use `browser = await Box().connect(p)`.

## With Browser Use and other CDP clients

`Box().cdp_url()` gives a CDP address for one connection, to be opened within a minute.

```python
from browser_use import Agent, Browser
from staticbox import Box

browser = Browser(cdp_url=Box().cdp_url())
agent = Agent(task="List the products on https://staticbox.co/demo-store", llm=llm, browser=browser)
```

## When a site needs a person

Your script never needs the password. Ask for the sign-in once, and the box keeps the login:

```python
import time

print(box.ask_human("Please sign in, then press Done."))   # a private link to the live browser
while not box.human_done():
    time.sleep(5)
```

## The key

The first call saves the key of your box in `~/.config/staticbox/key`, readable only by you. To use a box you already have, open it, choose **Connect agent** and put the key in `STATICBOX_KEY`. In CI, keep it as a secret.

When the free time is over, calls raise `StaticBoxError`. Its `link` opens the page where you can go on.

Use StaticBox for sites you own and accounts you are allowed to use ([terms](https://staticbox.co/terms)). Questions: hello@staticbox.co
