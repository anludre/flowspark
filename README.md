## FlowSpark

Публичный Figma‑плагин (Community), который по JSON генерирует дизайн‑систему, пресеты экранов (e‑commerce), прототип‑переходы и тепловые карты (симуляция), а также выдаёт рекомендации по конверсии. На выход для разработки — CSS tokens, Style Dictionary JSON и спецификации экранов с `data-testid`.

## KPI

- **минимальное время сборки**: ≤ 15 секунд на базовую ДС + один e‑com flow при разумных лимитах

## Локализация и темы

- **локали**: `en`, `ru`
- **темы**: `light`, `dark`

## Лимиты одного прогона

- **компоненты**: до 25 базовых компонентов
- **варианты**: до 200 variant‑инстансов
- **иерархия**: до 600–800 нод
- **экраны**: до 8 мобильных или 4 десктопных
- **теплокарта**: до 2 000 симулированных событий

## Монорепозиторий `flowspark/`

- `backend/` — FastAPI + Celery + Redis + опционально Supabase‑клиент
- `frontend/` — Next.js 14 + Tailwind + Playwright
- `infra/` — docker‑compose, `Dockerfile.backend`, `Dockerfile.frontend`
- `docs/` — спецификации плагина: overview, schema, mapping, flows, insights, heatmap, export, QA, manifest
- **корневые файлы**: `.env.example`, `.gitignore`, `Makefile`, `README.md`

## Целевые среды

- **Python**: 3.12
- **Node.js**: 20
- **Запуск**: локально, через Docker Compose, а также сборка в GitHub Codespaces

## Definition of Done (MVP)

1. `backend` отвечает на `/healthz` (200, `{ "status": "ok" }`), есть Celery‑задача `ping -> "pong"`, pytest проходит.
2. `frontend` отображает “Hello, World”, e2e Playwright проходит.
3. `docs/plugin/*` полно описывают JSON‑схему, маппинг ролей, пресеты, инсайты, теплокарту, экспорт и QA‑чеклист.
4. `README.md` с инструкциями запуска (локально и через compose), проверками и Changelog‑секцией.
5. Проект поднимается `make dev`.

## Быстрый старт (локально)

1. Установите Python 3.12 и Node.js 20 (Docker — опционально для будущего compose-запуска).
2. Перейдите в монорепозиторий и подготовьте переменные окружения:
   ```bash
   cd flowspark
   cp .env.example .env
   ```
3. Запустите окружение (пока skeleton):
   ```bash
   make dev
   ```

## Запуск локально (кратко)

```bash
# Backend (FastAPI)
cd flowspark && uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload

# Frontend (Next.js)
cd flowspark/frontend && npm run dev
```

## Структура монорепозитория

```
flowspark/
  ├─ backend/           # FastAPI + Celery + Redis (+ опц. Supabase)
  ├─ frontend/          # Next.js 14 + Tailwind + Playwright
  ├─ infra/             # docker-compose, Dockerfile.backend, Dockerfile.frontend
  ├─ docs/              # plugin specs: overview, schema, mapping, flows, insights, heatmap, export, QA, manifest
  ├─ .env.example
  ├─ .gitignore
  ├─ Makefile           # цели: dev, rebuild, logs, down, test
  └─ README.md
```

## Запуск через Docker Compose

Рекомендуемый способ: через `make dev`.

```bash
cd flowspark
make dev
```

Альтернатива (вручную):

```bash
cd flowspark/infra
docker compose build && docker compose up
```

## Проверка /healthz (после реализации backend)

Ожидается: `GET /healthz` → `200 {"status":"ok"}`.

```bash
curl -sS http://localhost:8000/healthz | jq
```

## Тесты

- Backend: `pytest` (будет добавлено в `flowspark/backend/`).
- Frontend: e2e `Playwright` (будет добавлено в `flowspark/frontend/`).
- Запуск из монорепозитория:

```bash
cd flowspark
make test
```

## Проверки

```bash
# Backend healthz
curl -sS http://localhost:8000/healthz

# Frontend доступность
curl -sSI http://localhost:3000 | head -n 1
```

## CI/CD (скелет)

- GitHub Actions: lint → test → build → deploy (матрица: Python 3.12, Node 20; сборка docker-образов; публикация артефактов)
- Будет добавлено в `.github/workflows/` в следующих итерациях.

## Changelog

- Ведите изменения в формате Keep a Changelog (дата, Added/Changed/Fixed/Removed).
- Первый релиз: MVP с целями из Definition of Done.

### v0.0.1

- Инициализация монорепозитория: `backend/`, `frontend/`, `infra/`, `docs/`, базовые скрипты и документация

## Переменные окружения

Используйте `flowspark/.env.example` как шаблон и скопируйте его в `.env`:

```bash
cd flowspark
cp .env.example .env
```

Ключевые переменные:
- `ENV` — окружение (`development` по умолчанию)
- `BACKEND_PORT` — порт backend (по умолчанию 8000)
- `FRONTEND_PORT` — порт frontend (по умолчанию 3000)
- `SUPABASE_URL`, `SUPABASE_KEY` — креды для Supabase (опционально)
- `REDIS_URL` — базовый Redis (по умолчанию `redis://localhost:6379/0`)
- `CELERY_BROKER_URL`, `CELERY_RESULT_BACKEND` — если не заданы, берутся из `REDIS_URL` (следующие индексы БД)
- `CORS_ORIGINS` — список разрешённых источников (JSON или список через запятую)
- `NEXT_PUBLIC_BACKEND_URL` — публичный URL API для фронтенда

Пример `.env` (локально):

```env
ENV=development
BACKEND_PORT=8000
FRONTEND_PORT=3000
SUPABASE_URL=
SUPABASE_KEY=
REDIS_URL=redis://localhost:6379/0
CELERY_BROKER_URL=redis://localhost:6379/1
CELERY_RESULT_BACKEND=redis://localhost:6379/2
CORS_ORIGINS=["http://localhost:3000","http://127.0.0.1:3000"]
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

## Frontend (Next.js) — запуск и тесты

```bash
cd flowspark/frontend
npm install

# Dev сервер (по умолчанию порт 3000)
npm run dev

# E2E тесты (Playwright; автозапуск dev-сервера)
npm run e2e
```

## Backend (FastAPI) — запуск и тесты

```bash
cd flowspark
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r backend/requirements.txt

# Запуск API (порт 8000 по умолчанию)
uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload

# Тесты (pytest)
pytest backend/tests -q
```

## Docker Compose — запуск

```bash
cd flowspark/infra
# сборка образов
docker compose build
# запуск всех сервисов (backend, worker, frontend, redis)
docker compose up
# остановка
docker compose down

# логи конкретного сервиса
docker compose logs -f backend
```

Бэкенд будет доступен по `http://localhost:${BACKEND_PORT:-8000}` (по умолчанию 8000), фронтенд — по `http://localhost:${FRONTEND_PORT:-3000}` (по умолчанию 3000).

Быстрая проверка Celery-задачи `ping` внутри контейнера:

```bash
cd flowspark/infra
docker compose run --rm backend python -c "from backend.tasks.ping import ping; print(ping())"
# ожидаемый вывод: pong
```

## Makefile (обзор целей)

В `flowspark/Makefile` предусмотрены цели:
- `dev` — запуск дев-окружения (скелет; будет переведено на docker compose)
- `rebuild` — пересборка окружения (скелет)
- `logs` — просмотр логов (скелет)
- `down` — остановка окружения (скелет)
- `test` — запуск тестов (скелет)

В последующих шагах цели будут переключены на `docker compose` из `flowspark/infra/`.

## Codespaces

Репозиторий рассчитан на сборку в GitHub Codespaces. Добавление devcontainer-конфигурации (`.devcontainer/`) запланировано; после добавления окружение поднимется автоматически с установленными версиями Python 3.12 и Node.js 20.
