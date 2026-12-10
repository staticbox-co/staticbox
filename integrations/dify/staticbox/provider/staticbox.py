from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from staticbox_api import authorized_url, request


class StaticBoxProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        try:
            authorized_url(credentials.get("staging_url", ""))
            request(credentials.get("api_key", "").strip())
        except ValueError as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
