## FlowSpark Monorepo

Публичный Figma‑плагин (Community), который по JSON генерирует дизайн‑систему, пресеты экранов (e‑commerce), прототип‑переходы и тепловые карты (симуляция), а также выдаёт рекомендации по конверсии. На выход для разработки — CSS tokens, Style Dictionary JSON и спецификации экранов с `data-testid`.

### KPI
- **сборка ≤ 15 секунд** на базовую ДС + один e‑com flow при разумных лимитах

### Локали и темы
- **локали**: `en`, `ru`
- **темы**: `light`, `dark`

### Лимиты одного прогона
- до 25 базовых компонентов
- до 200 variant‑инстансов
- до 600–800 нод
- до 8 мобильных или 4 десктопных экранов
- теплокарта до 2 000 симулированных событий

### Структура репозитория
```
flowspark/
  ├─ backend/
  ├─ frontend/
  ├─ infra/
  ├─ docs/
  ├─ .env.example
  ├─ .gitignore
  ├─ Makefile
  └─ README.md
```

## Быстрый старт (Docker Compose)
1. Установите Docker и Docker Compose.
2. Скопируйте переменные окружения и поднимите окружение:
   ```bash
   cp .env.example .env
   make dev
   ```
3. Сервисы:
   - Backend: http://localhost:8000
   - Frontend: http://localhost:3000
   - Redis: localhost:6379

## Управление окружением
- Логи: `make logs`
- Остановить: `make down`
- Пересобрать: `make rebuild`

## Health check
- Backend: `GET http://localhost:8000/healthz` → `200 {"status":"ok"}`
- Frontend: `GET http://localhost:3000/api/healthz` → `200 {"status":"ok"}`
  ```bash
  curl -sS http://localhost:8000/healthz | jq
  curl -sS http://localhost:3000/api/healthz | jq
  ```

## Тесты
- Backend: `pytest -q` внутри контейнера
- Frontend: e2e Playwright
- Запуск из директории `flowspark/`:
  ```bash
  make test
  ```

## CI/CD (скелет)
- GitHub Actions: lint + test матрица (py3.12, node20), build docker images, publish artifacts.
- Будет добавлено в `.github/workflows/` в следующих итерациях.

## Changelog
### v0.0.1 (MVP skeleton)
- Backend FastAPI `/healthz` → 200 {"status":"ok"}
- Celery worker с задачей `ping` → "pong"
- Frontend Next.js с главной страницей и `/api/healthz`
- E2E тест Playwright для "Hello, World"
- Docker Compose: backend, worker, frontend, redis
- Makefile цели для dev/logs/down/test
- Документация плагина: `docs/plugin/*` заполнены
