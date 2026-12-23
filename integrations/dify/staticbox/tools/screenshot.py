from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from staticbox_api import StaticBoxError, request


class Screenshot(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        kind, picture = request(self.runtime.credentials.get("api_key"), "/api/browser/screenshot", {})
        if not kind.startswith("image/"):
            raise StaticBoxError("StaticBox did not return a picture. Open a page first.")
        ending = "png" if kind == "image/png" else "jpg"
        yield self.create_blob_message(picture, meta={"mime_type": kind, "filename": f"page.{ending}"})
