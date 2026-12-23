from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from staticbox_api import as_text, call, page_text


class Click(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        key = self.runtime.credentials.get("api_key")
        call(key, "click", {"ref": str(tool_parameters.get("ref") or "")})
        page = page_text(call(key, "snapshot"), tool_parameters.get("max_characters"))
        yield self.create_text_message(as_text(page))
