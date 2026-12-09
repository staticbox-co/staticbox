#!/bin/sh
set -eu

: "${STATICBOX_KEY:?Set STATICBOX_KEY to the API key for your StaticBox.}"

export PLAYWRIGHT_MCP_CDP_ENDPOINT=wss://staticbox.co/cdp
export PLAYWRIGHT_MCP_CDP_HEADERS="Authorization: Bearer $STATICBOX_KEY"
export PLAYWRIGHT_MCP_CLOSE_TABS_ON_DISCONNECT=false
unset STATICBOX_KEY

exec npx --yes @playwright/mcp@0.0.86
