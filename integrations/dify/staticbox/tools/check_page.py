from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from staticbox_api import call, public_url, summarize


class CheckPage(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        credentials = self.runtime.credentials
        url = public_url(tool_parameters.get("url") or credentials.get("staging_url"))
        result = call(credentials.get("api_key"), "check_page", {"url": url, "screenshot": False})
        yield self.create_json_message(summarize(result))
