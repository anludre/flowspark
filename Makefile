SHELL := /bin/bash

.PHONY: help dev rebuild logs down test

help:
	@echo "FlowSpark monorepo Makefile"
	@echo "Available targets:"
	@echo "  make dev      - start dev environment (docker compose)"
	@echo "  make rebuild  - rebuild containers"
	@echo "  make logs     - tail service logs"
	@echo "  make down     - stop environment"
	@echo "  make test     - run tests (backend pytest + frontend e2e)"

# Select docker compose CLI (plugin or legacy) and compose file via env var for compatibility
ifndef COMPOSE_CMD
COMPOSE_CMD := $(shell if docker compose version >/dev/null 2>&1; then echo 'docker compose'; \
  elif command -v docker-compose >/dev/null 2>&1; then echo 'docker-compose'; \
  else echo 'false'; fi)
endif
COMPOSE_FILE_PATH := infra/docker-compose.yml

dev:
	@echo "[dev] Starting FlowSpark dev environment via docker compose..."
	@test -f .env || (echo "[dev] Creating .env from .env.example" && cp .env.example .env)
	@test "$(COMPOSE_CMD)" != "false" || (echo "[dev] Docker Compose is not installed. Please install Docker Desktop or docker-compose." && exit 1)
	COMPOSE_FILE=$(COMPOSE_FILE_PATH) $(COMPOSE_CMD) up -d --build
	@echo "[dev] Services: backend, worker, frontend, redis"

rebuild:
	@echo "[rebuild] Rebuilding containers..."
	@test "$(COMPOSE_CMD)" != "false" || (echo "[rebuild] Docker Compose is not installed." && exit 1)
	COMPOSE_FILE=$(COMPOSE_FILE_PATH) $(COMPOSE_CMD) build --no-cache

logs:
	@test "$(COMPOSE_CMD)" != "false" || (echo "[logs] Docker Compose is not installed." && exit 1)
	COMPOSE_FILE=$(COMPOSE_FILE_PATH) $(COMPOSE_CMD) logs -f

down:
	@test "$(COMPOSE_CMD)" != "false" || (echo "[down] Docker Compose is not installed." && exit 1)
	COMPOSE_FILE=$(COMPOSE_FILE_PATH) $(COMPOSE_CMD) down -v

test:
	@echo "[test] Running backend tests (pytest)"
	@if [ "$(COMPOSE_CMD)" != "false" ]; then \
		COMPOSE_FILE=$(COMPOSE_FILE_PATH) $(COMPOSE_CMD) exec -T backend pytest -q || (echo "[test] Backend tests failed" && exit 1); \
	else \
		echo "[test] Compose not available; running locally"; \
		cd backend && python -m pip install --upgrade pip >/dev/null 2>&1 || true; \
		cd backend && pip install -q -r requirements.txt || exit 1; \
		PYTHONPATH=. pytest -q backend/tests || (echo "[test] Backend tests failed" && exit 1); \
	fi
	@echo "[test] Running frontend e2e (Playwright)"
	cd frontend && npm install --no-audit --no-fund && npx playwright install chromium --with-deps=false && npm run e2e || (echo "[test] Frontend e2e failed" && exit 1)
