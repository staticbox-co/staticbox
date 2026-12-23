#!/bin/sh
# sh run.sh start   start a free browser once and print its link, or say where your browser stands
# sh run.sh         run Playwright MCP against that browser (this is what your MCP client starts)
set -eu

folder="$HOME/.config/staticbox"
key="${STATICBOX_KEY:-}"
if [ -z "$key" ] && [ -s "$folder/key" ]; then key=$(cat "$folder/key"); fi

field() { printf '%s' "$answer" | grep -o "\"$1\": *\"[^\"]*\"" | cut -d'"' -f4 | grep .; }

if [ "${1:-}" = start ]; then
  if [ -n "$key" ]; then
    answer=$(printf 'header = "Authorization: Bearer %s"\n' "$key" | curl -fsS -K - https://staticbox.co/api/me)
    if link=$(field claim_url); then
      echo "Watch your browser here. Add an email there to keep it free for 7 days, no card: $link"
      exit
    fi
    field say_to_human || echo "Your browser is ready. Watch it at https://staticbox.co/box"
    exit
  fi
  answer=$(curl -fsS -X POST 'https://staticbox.co/api/start?ref=playwright_mcp_setup')
  key=$(field api_key)
  umask 077
  mkdir -p "$folder"
  printf '%s\n' "$key" > "$folder/key"
  echo "Your browser is running, free for 5 minutes. Watch it here, and add an email there to keep it free for 7 days, no card:"
  field claim_url
  exit
fi

if [ -z "$key" ]; then
  echo "No StaticBox browser yet. Run once: sh $0 start" >&2
  exit 1
fi

export PLAYWRIGHT_MCP_CDP_ENDPOINT=wss://staticbox.co/cdp
export PLAYWRIGHT_MCP_CDP_HEADERS="Authorization: Bearer $key"
export PLAYWRIGHT_MCP_CLOSE_TABS_ON_DISCONNECT=false
unset STATICBOX_KEY key

exec npx --yes @playwright/mcp@0.0.86
