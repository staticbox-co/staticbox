from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from staticbox_api import authorized_url, request, summarize


class CheckPage(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        credentials = self.runtime.credentials
        staging_url = authorized_url(credentials.get("staging_url", ""))
        result = summarize(request(credentials.get("api_key", "").strip(), staging_url))
        yield self.create_json_message(result)
