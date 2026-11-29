#!/usr/bin/env bash

set -e

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

cd "$PROJECT_ROOT"

if [ ! -f "$PROJECT_ROOT/pyproject.toml" ]; then
    echo "Error: No se encontró pyproject.toml en $PROJECT_ROOT" >&2
    exit 1
fi

# Update uv.
uv self update

# Sync and update project dependencies.
uv sync --upgrade

# Initialize the Reflex project if needed.
uv run reflex init

# Export the production frontend as a zip archive.
rm -f frontend.zip
REFLEX_API_URL=https://link-bio-web.onrender.com uv run reflex export --frontend-only --env prod --zip-dest-dir "$PROJECT_ROOT"

# Extract the frontend into the public directory.
rm -rf public
mkdir -p public
unzip -q -o frontend.zip -d public

# Remove the temporary frontend archive.
rm -f frontend.zip