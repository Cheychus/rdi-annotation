FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y git git-lfs \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/annotator

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY annotate.py .
COPY mappings/ ./mappings/