# Stage 1: Builder
FROM python:3.11-slim AS builder
ENV PATH="/opt/venv/bin:$PATH"
RUN python -m venv /opt/venv
WORKDIR /build
# Exact versions (requirements.lock), so the image matches the dev venv.
COPY requirements.lock .
RUN pip install -r requirements.lock

# depending on .dockerignore
COPY . .

# Stage 2: Production
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /opt/venv /opt/venv
COPY --from=builder /build/calculations ./calculations
COPY --from=builder /build/constants ./constants
COPY --from=builder /build/ephemeris ./ephemeris
COPY --from=builder /build/models   ./models
COPY --from=builder /build/routers ./routers
COPY --from=builder /build/services ./services
COPY --from=builder /build/static ./static
COPY --from=builder /build/config.py .
COPY --from=builder /build/main.py .
COPY --from=builder /build/activity.py .

ENV PATH="/opt/venv/bin:$PATH"

# Set by ./bld. Kept late so a new version only rebuilds the layers below.
ARG APP_VERSION=dev
ARG GIT_SHA=
ENV APP_VERSION=$APP_VERSION GIT_SHA=$GIT_SHA

EXPOSE 8000
RUN mkdir -p /app/data
# Use a JSON array to ensure correct execution
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "5"]
