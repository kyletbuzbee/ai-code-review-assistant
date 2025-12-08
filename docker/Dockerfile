# docker/Dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml .
RUN pip install --upgrade pip && pip install . --no-cache-dir
COPY src/ src/
ENV PYTHONUNBUFFERED=1
CMD ["uvicorn", "src.app:app", "--host", "0.0.0.0", "--port", "8080"]
