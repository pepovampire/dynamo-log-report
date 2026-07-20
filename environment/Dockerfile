FROM ubuntu:22.04@sha256:ed154460651b05ddcb6b27d9e0ddf4ff168bdd123ddb54e339a66710777e4875

# Install system dependencies & pytest runtime dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 \
    python3-pip \
    jq \
    && rm -rf /var/lib/apt/lists/*

RUN pip3 install --no-cache-dir pytest

WORKDIR /workspace
