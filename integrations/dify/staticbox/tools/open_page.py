from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from staticbox_api import as_text, call, page_text, public_url


class OpenPage(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        answer = call(self.runtime.credentials.get("api_key"), "navigate", {"url": public_url(tool_parameters.get("url"))})
        page = page_text(answer, tool_parameters.get("max_characters"))
        yield self.create_text_message(as_text(page))
