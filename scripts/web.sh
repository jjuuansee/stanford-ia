#!/usr/bin/env bash
# Regenera Markdown + datos y sirve la web en http://localhost:8765 (el reproductor de YouTube necesita http).
cd "$(dirname "$0")/.."
python3 scripts/generar.py
puerto=${1:-8765}
(sleep 1; xdg-open "http://localhost:$puerto" >/dev/null 2>&1) &
exec python3 -m http.server "$puerto" --bind 127.0.0.1 --directory web
