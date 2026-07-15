FROM python:3.11-slim-bookworm@sha256:c06eb90184b2ffb3979ab58e807185966a3d9061556ad560e22709230554c03b

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
