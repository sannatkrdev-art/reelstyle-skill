#!/usr/bin/env bash
# Check and install what the skill needs. Safe to run again. Nothing is installed without printing it first.
set -u; HERE="$(cd "$(dirname "$0")/.." && pwd)"; ok=1
need(){ command -v "$1" >/dev/null 2>&1; }
echo "== reelstyle setup =="
need ffmpeg  && echo "ok  ffmpeg" || { echo "MISSING ffmpeg   -> macOS: brew install ffmpeg | Windows: winget install ffmpeg | Linux: apt install ffmpeg"; ok=0; }
need node    && echo "ok  node $(node -v)" || { echo "MISSING node 18+ -> https://nodejs.org"; ok=0; }
PY=""; for c in python3.12 python3.11 python3.10 python3; do need $c && { PY=$c; break; }; done
[ -n "$PY" ] && echo "ok  $PY" || { echo "MISSING python 3.10-3.12"; ok=0; }
[ $ok -eq 1 ] || { echo "Install the missing tools above, then run this again."; exit 1; }
if [ ! -d "$HERE/.venv" ]; then echo "creating python environment in $HERE/.venv"; $PY -m venv "$HERE/.venv" || exit 1; fi
"$HERE/.venv/bin/pip" -q install --upgrade pip >/dev/null
echo "installing python packages: faster-whisper opencv-python-headless numpy pillow"
"$HERE/.venv/bin/pip" -q install faster-whisper opencv-python-headless numpy pillow || exit 1
if [ "$(uname)" = "Darwin" ]; then echo "installing macOS mask packages: pyobjc-framework-Vision pyobjc-framework-Quartz"; "$HERE/.venv/bin/pip" -q install pyobjc-framework-Vision pyobjc-framework-Quartz || exit 1
else echo "NOTE: the built-in person mask uses Apple Vision (macOS only). On this system use the 'editorial' layout (no cut-out) or supply your own mask frames in mask/."; fi
if [ ! -d "$HERE/scripts/node_modules/puppeteer-core" ] || [ ! -d "$HERE/scripts/node_modules/three" ]; then echo "installing node packages from scripts/package.json: puppeteer-core three"; (cd "$HERE/scripts" && npm install --silent) || exit 1; fi
echo "== ready =="
