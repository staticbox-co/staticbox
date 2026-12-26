import sys

import staticbox
from strands import Agent
from strands.models.gemini import GeminiModel
from strands.tools.mcp import MCPClient

staticbox.TAG = "strands_guide"

SIGN_IN = (
    "Open https://staticbox.co/demo-store, sign in as demo with the password demo, "
    "then list the products and their prices."
)

browser = MCPClient(
    url="https://staticbox.co/mcp",
    headers={"Authorization": f"Bearer {staticbox.Box().key}"},
)
agent = Agent(model=GeminiModel(model_id="gemini-3.8-flash"), tools=[browser])
agent(" ".join(sys.argv[1:]) or SIGN_IN)
print()
