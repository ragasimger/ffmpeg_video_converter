FROM python:3.13.5-slim-bullseye


ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        ffmpeg \
        libavresample4 \
    && rm -rf /var/lib/apt/lists/* \
    && ffmpeg -version

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir uv

# working directory
WORKDIR /app


COPY pyproject.toml ./
# RUN uv pip install --no-deps . && \
#     uv pip install -e .

RUN uv pip install --system .


COPY . .

EXPOSE 9000

CMD ["uvicorn", "apps.main:app", "--host", "0.0.0.0", "--port", "9000"]