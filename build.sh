#!/usr/bin/env bash

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_ROOT"

if ! command -v uv >/dev/null 2>&1; then
    echo "Error: uv no está instalado o no está disponible en PATH." >&2
    exit 1
fi

if [[ ! -f "$PROJECT_ROOT/pyproject.toml" || ! -f "$PROJECT_ROOT/uv.lock" ]]; then
    echo "Error: pyproject.toml y uv.lock deben existir en $PROJECT_ROOT." >&2
    exit 1
fi

export REFLEX_API_URL="${REFLEX_API_URL:-https://link-bio-web.onrender.com}"

# Install the exact locked runtime dependencies for a reproducible CI build.
uv sync --locked --no-dev

# Export the static frontend; Reflex writes it to .web/build/client.
uv run --locked reflex export --frontend-only --env prod --no-zip

CLIENT_BUILD_DIR="$PROJECT_ROOT/.web/build/client"
if [[ ! -d "$CLIENT_BUILD_DIR" ]]; then
    echo "Error: Reflex no generó el frontend esperado en $CLIENT_BUILD_DIR." >&2
    exit 1
fi

# Stage the output so a failed export or copy does not erase the existing public directory.
OUTPUT_DIR="$(mktemp -d "$PROJECT_ROOT/.public-build.XXXXXX")"
trap 'rm -rf "$OUTPUT_DIR"' EXIT
cp -a "$CLIENT_BUILD_DIR/." "$OUTPUT_DIR/"

rm -rf "$PROJECT_ROOT/public"
mv "$OUTPUT_DIR" "$PROJECT_ROOT/public"
