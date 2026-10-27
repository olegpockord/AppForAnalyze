FROM python:3.12.14-slim

ENV PYTHONUNBUFFERED=1 \
    TOKENIZERS_PARALLELISM=false \
    OMP_NUM_THREADS=1 \
    MKL_NUM_THREADS=1 \
    PYTHONDONTWRITEBYTECODE=1

RUN apt-get update && apt-get install -y curl

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

COPY requirements.txt ./requirements.txt

RUN uv pip install torch --index-url https://download.pytorch.org/whl/cpu --system

RUN uv pip install -r requirements.txt --system

WORKDIR /AppForAnalyze

COPY . .

RUN chmod -R 777 ./
