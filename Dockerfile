FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY src/ ./src/
COPY data/ ./data/

# Run as an unprivileged user in the container.
RUN useradd --create-home appuser
USER appuser

ENTRYPOINT ["python", "-m", "src.component"]
