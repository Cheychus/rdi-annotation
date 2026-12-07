FROM python:3.12-slim

LABEL org.opencontainers.image.source https://github.com/cheychus/rdi-annotation

RUN apt-get update \
    && apt-get install -y git git-lfs \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/annotator

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY annotate.py .
COPY mappings/ ./mappings/