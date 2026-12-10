#!/usr/bin/env bash
set -euo pipefail

source_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd -- "$source_dir/../.." && pwd)"
output_dir="$(realpath -- "${1:-.}")"
package_dir="$(mktemp -d)"
trap 'rm -rf -- "$package_dir"' EXIT

mkdir -p -- "$package_dir/StaticBoxStagingCheck"
cp -- "$source_dir/vss-extension.json" "$source_dir/README.md" "$repo_root/LICENSE" "$package_dir/"
cp -- "$repo_root/assets/icon-512.png" "$package_dir/icon.png"
cp -- "$source_dir"/StaticBoxStagingCheck/{task.json,index.cjs} "$package_dir/StaticBoxStagingCheck/"
check_file="$package_dir/StaticBoxStagingCheck/check-page.cjs"
curl --fail --silent --show-error --location --proto '=https' \
  --connect-timeout 10 --max-time 30 \
  'https://raw.githubusercontent.com/staticbox-co/staging-check-action/4eecc6da325227bc28aa89ecad6582cb38ca96f1/index.js' \
  --output "$check_file"
printf '%s  %s\n' 'ffb596b48b4d6dc63921824b9b81fc7cfeeb8cba5b826d5b5b87a13aad647ddf' "$check_file" |
  sha256sum --check --status

npx --yes tfx-cli@0.24.2 extension create \
  --root "$package_dir" --manifest-globs vss-extension.json --output-path "$output_dir"
