FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY pyproject.toml README.md requirements.txt ./
COPY src/ ./src/
RUN pip install --no-cache-dir -r requirements.txt

RUN adduser --disabled-password --gecos "" --home /app app \
    && chown app:app /app

COPY . .
USER app

EXPOSE 8000

CMD ["reflex", "run", "--env", "prod", "--backend-only", "--backend-host", "0.0.0.0", "--backend-port", "8000"]

