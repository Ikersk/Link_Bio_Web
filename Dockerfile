# Imagen base con Python 3.13; "slim" reduce el tamaño de la imagen.
FROM python:3.13-slim

# Evita archivos .pyc y muestra los logs de Python inmediatamente.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Establece la carpeta de trabajo dentro del contenedor.
WORKDIR /app

# Copia primero los archivos de dependencias para aprovechar la caché de Docker.
COPY pyproject.toml README.md requirements.txt ./
# Copia el código fuente antes de instalar, necesario para la dependencia editable.
COPY src/ ./src/
# Instala las dependencias de Python sin guardar la caché de pip.
RUN pip install --no-cache-dir -r requirements.txt

# Crea un usuario sin privilegios y le da acceso a la carpeta de la aplicación.
RUN adduser --disabled-password --gecos "" --home /app app \
    && chown app:app /app

# Copia el resto del proyecto; .dockerignore excluye archivos innecesarios.
COPY . .
# Ejecuta la aplicación como usuario sin privilegios, no como root.
USER app

# Documenta el puerto en el que escuchará el backend.
EXPOSE 8000

# Inicia Reflex en producción, solo con el backend y accesible desde fuera del contenedor.
CMD ["reflex", "run", "--env", "prod", "--backend-only", "--backend-host", "0.0.0.0", "--backend-port", "8000"]

