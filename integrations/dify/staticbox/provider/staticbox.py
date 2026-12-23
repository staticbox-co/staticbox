from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from staticbox_api import public_url, request


class StaticBoxProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        try:
            if (credentials.get("staging_url") or "").strip():
                public_url(credentials["staging_url"])
            request(credentials.get("api_key"), "/api/me", timeout=15)
        except ValueError as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
