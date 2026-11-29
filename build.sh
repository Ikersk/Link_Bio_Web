#!/usr/bin/env bash

# Detiene el script ante errores, variables sin definir o fallos dentro de una tubería.
set -euo pipefail

# Encuentra la carpeta del proyecto a partir de la ubicación de este script.
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_ROOT"

# Comprueba que uv esté instalado antes de usarlo.
if ! command -v uv >/dev/null 2>&1; then
    echo "Error: uv no está instalado o no está disponible en PATH." >&2
    exit 1
fi

# Comprueba que existan la configuración del proyecto y su archivo de versiones fijadas.
if [[ ! -f "$PROJECT_ROOT/pyproject.toml" || ! -f "$PROJECT_ROOT/uv.lock" ]]; then
    echo "Error: pyproject.toml y uv.lock deben existir en $PROJECT_ROOT." >&2
    exit 1
fi

# Usa la URL indicada en el entorno o, si no existe, la URL pública del backend.
export REFLEX_API_URL="${REFLEX_API_URL:-https://link-bio-web.onrender.com}"

# Instala las dependencias fijadas en uv.lock sin incluir las de desarrollo.
uv sync --locked --no-dev

# Exporta el frontend optimizado para producción, sin crear un archivo ZIP.
# Reflex guarda los archivos estáticos en .web/build/client.
uv run --locked reflex export --frontend-only --env prod --no-zip

# Guarda en una variable la ubicación esperada de los archivos exportados.
CLIENT_BUILD_DIR="$PROJECT_ROOT/.web/build/client"
# Si Reflex no generó esa carpeta, termina con un mensaje claro.
if [[ ! -d "$CLIENT_BUILD_DIR" ]]; then
    echo "Error: Reflex no generó el frontend esperado en $CLIENT_BUILD_DIR." >&2
    exit 1
fi

# Prepara una carpeta temporal para conservar public mientras se genera y copia el nuevo frontend.
OUTPUT_DIR="$(mktemp -d "$PROJECT_ROOT/.public-build.XXXXXX")"
# Limpia la carpeta temporal al salir, incluso si ocurre un error.
trap 'rm -rf "$OUTPUT_DIR"' EXIT
# Copia también los archivos ocultos y conserva sus atributos.
cp -a "$CLIENT_BUILD_DIR/." "$OUTPUT_DIR/"

# Reemplaza el frontend anterior por el nuevo resultado.
rm -rf "$PROJECT_ROOT/public"
mv "$OUTPUT_DIR" "$PROJECT_ROOT/public"
