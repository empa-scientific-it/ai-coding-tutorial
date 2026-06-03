FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml ./
COPY app/ ./

RUN pip install --no-cache-dir .

ENV WORKSPACE_PATH=/workspace
ENV RUBRIC_PATH=/exercise/rubric.yaml
ENV PROJECT_ROOT=/

EXPOSE 10000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "10000"]
