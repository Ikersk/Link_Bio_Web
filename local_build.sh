#!/usr/bin/env bash

# Detiene el script si algún comando falla.
set -e

# Busca la carpeta del proyecto a partir de la ubicación de este archivo.
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Ejecuta los comandos desde la carpeta del proyecto.
cd "$PROJECT_ROOT"

# Comprueba que el proyecto tenga su archivo de configuración.
if [ ! -f "$PROJECT_ROOT/pyproject.toml" ]; then
    echo "Error: No se encontró pyproject.toml en $PROJECT_ROOT" >&2
    exit 1
fi

# Actualiza uv a su versión más reciente.
uv self update

# Sincroniza el entorno virtual y actualiza las dependencias del proyecto.
uv sync --upgrade

# Inicializa la estructura de Reflex si hace falta.
uv run reflex init

# Elimina un ZIP anterior para evitar extraer un resultado viejo.
rm -f frontend.zip

# Exporta el frontend optimizado para producción en un archivo ZIP.
uv run reflex export --frontend-only --env prod --zip-dest-dir "$PROJECT_ROOT"

# Reemplaza la carpeta public con el contenido exportado por Reflex.
rm -rf public
mkdir -p public
unzip -q -o frontend.zip -d public

# Borra el ZIP temporal una vez extraído.
rm -f frontend.zip
