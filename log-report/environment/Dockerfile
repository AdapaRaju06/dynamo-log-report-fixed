FROM python:3.11-slim@sha256:c221bcaf6e8633b455b8eb8db6c2212a4df64467c699fa847120790753f2c505

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json

WORKDIR /app

# Only copy over the evaluation context assets needed
COPY access.log /app/access.log
