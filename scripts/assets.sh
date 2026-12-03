#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p .tools
case "$(uname -s)-$(uname -m)" in
 Linux-x86_64) platform=linux-x64 ;;
 Linux-aarch64) platform=linux-arm64 ;;
 Darwin-arm64) platform=macos-arm64 ;;
 Darwin-x86_64) platform=macos-x64 ;;
 *) echo "Unsupported platform. Run under Linux, macOS or WSL." >&2; exit 1 ;;
esac
cli=".tools/tailwindcss-v4.1.17-$platform"
if [[ ! -x "$cli" ]]; then
  curl -fLsS --retry 2 "https://github.com/tailwindlabs/tailwindcss/releases/download/v4.1.17/tailwindcss-$platform" -o "$cli.tmp"
  chmod +x "$cli.tmp"
  mv "$cli.tmp" "$cli"
fi
curl -fLsS --retry 2 https://cdn.jsdelivr.net/npm/htmx.org@2.0.8/dist/htmx.min.js -o static/htmx.min.js.tmp
mv static/htmx.min.js.tmp static/htmx.min.js
"$cli" -i assets/tailwind.css -o static/app.css --minify
