#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

# Compile les données JSON publiques en mode fail-fast (zéro repli silencieux)
# avec contrôle de cohérence transitive exacte sur ../uv.lock (B8).
if command -v uv >/dev/null 2>&1; then
  if [ -f "../uv.lock" ] && [ -d "../.venv" ]; then
    uv run --no-sync python scripts/verify_build_env.py
    uv run --no-sync python scripts/build_data.py
  elif [ -f "../uv.lock" ]; then
    # Environnement Cloudflare sans .venv préexistant : résolution transitive exacte depuis uv.lock
    uv sync --frozen --no-dev
    uv run --no-sync python scripts/verify_build_env.py
    uv run --no-sync python scripts/build_data.py
  else
    echo "ERREUR : ../uv.lock introuvable — build reproductible impossible." >&2
    exit 1
  fi
else
  # Repli sans uv : extrait la fermeture transitive exacte depuis ../uv.lock
  PINS="$(python3 scripts/verify_build_env.py --print-pins)"
  LOCK_HASH="$(printf '%s' "$PINS" | python3 -c 'import hashlib,sys; print(hashlib.sha256(sys.stdin.read().encode()).hexdigest()[:12])')"
  VENV_DIR="/tmp/vf-build-venv-${LOCK_HASH}"
  if [ ! -x "$VENV_DIR/bin/python" ]; then
    python3 -m venv "$VENV_DIR"
    # shellcheck disable=SC2086
    "$VENV_DIR/bin/pip" install --quiet --no-cache-dir --no-deps $PINS
  fi
  "$VENV_DIR/bin/python" scripts/verify_build_env.py
  "$VENV_DIR/bin/python" scripts/build_data.py
fi

if [ "${1:-}" = "--data-only" ]; then
  exit 0
fi

# Vérification TypeScript et build de production Vite unique (cohérent avec web/wrangler.jsonc -> ./dist)
npx tsc --noEmit
npx vite build --configLoader runner
