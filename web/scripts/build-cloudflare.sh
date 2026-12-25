#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

# Compile les données JSON publiques (nécessite uniquement numpy et jsonschema)
if command -v uv >/dev/null 2>&1; then
  uv run --no-project --with numpy --with jsonschema python scripts/build_data.py
else
  VENV_DIR="/tmp/vf-build-venv"
  if [ ! -x "$VENV_DIR/bin/python" ]; then
    if python3 -m venv "$VENV_DIR" 2>/dev/null; then
      "$VENV_DIR/bin/pip" install --quiet --no-cache-dir numpy jsonschema
    else
      python3 -m pip install --quiet --no-cache-dir --break-system-packages numpy jsonschema \
        || python3 -m pip install --quiet --no-cache-dir --user numpy jsonschema
      VENV_DIR=""
    fi
  fi
  if [ -n "$VENV_DIR" ]; then
    "$VENV_DIR/bin/python" scripts/build_data.py
  else
    python3 scripts/build_data.py
  fi
fi

if [ "${1:-}" = "--data-only" ]; then
  exit 0
fi

# Vérification TypeScript et build de production Vite
npx tsc --noEmit
npx vite build --configLoader runner
