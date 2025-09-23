from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .settings import get_settings
from .routers import health as health_router
from .routers import webhook as webhook_router
from .routers import supabase as supabase_router


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title="FlowSpark Backend", version="0.1.0")

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Routers
    app.include_router(health_router.router)
    app.include_router(webhook_router.router)
    app.include_router(supabase_router.router)

    return app


app = create_app()

