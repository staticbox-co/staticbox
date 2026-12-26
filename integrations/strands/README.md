# Give a Strands agent a browser that keeps its logins

Let a [Strands](https://strandsagents.com) agent sign in to a site once, then use that login from a new Python process. Strands connects to StaticBox over MCP, so the agent can open pages, click, type, read, take screenshots and ask you to sign in yourself.

You need Python 3.10 or later and a [Gemini API key](https://aistudio.google.com/apikey). No StaticBox sign-up and no local browser needed. Run these commands in order from this directory.

```sh
python -m pip install "strands-agents[gemini]" staticbox
export GEMINI_API_KEY=your-key
python agent.py
python agent.py "Open https://staticbox.co/demo-store/products and tell me which product costs the least."
```

The first run signs in to our practice store and lists six products with their prices. The second run is a new process. It opens the product page without signing in again and answers Bike Light, $9.99.

The first run also starts a real Chrome in the cloud, free for 5 minutes, and prints a link where you can watch it. Add your email there to keep it free for 7 days, no card. After that it is $5 a month if you want to go on.

## Add it to your own agent

```python
from staticbox import Box
from strands import Agent
from strands.tools.mcp import MCPClient

browser = MCPClient(
    url="https://staticbox.co/mcp",
    headers={"Authorization": f"Bearer {Box().key}"},
)
agent = Agent(tools=[browser])
```

Without a `model`, Strands uses Amazon Bedrock and your AWS credentials. `agent.py` sets Gemini in the `model` argument. Put any other [Strands model provider](https://strandsagents.com/docs/user-guide/concepts/model-providers/) there.

## Sign in yourself

For your own accounts, the agent does not need your password:

```sh
python agent.py "Open https://github.com/login. I want to sign in there myself: give me a link where I can do it."
```

Open the link, sign in and press **Done**. The next run uses that login.

## Your key

The key of your browser is saved in `~/.config/staticbox/key`, readable only by you. To use a box you already have, open it, choose **Connect agent** and put the key in the `STATICBOX_KEY` environment variable.

Use sites and accounts you own or have permission to automate. [What StaticBox is and what it costs](https://staticbox.co/?ref=strands_guide)
