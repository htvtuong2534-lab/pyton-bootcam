
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY pyproject.toml requirements.txt ./

RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src

RUN pip install --no-cache-dir -e .

COPY data ./data

RUN mkdir -p /app/runtime-data

EXPOSE 8000

CMD ["uvicorn", "assistant_api.main:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000"]
