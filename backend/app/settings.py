from __future__ import annotations

from functools import lru_cache
from typing import List, Optional
from urllib.parse import urlparse, urlunparse

from pydantic import Field, ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False)

    # Environment
    ENV: str = Field(default="development")

    # Ports
    BACKEND_PORT: int = Field(default=8000)
    FRONTEND_PORT: int = Field(default=3000)

    # External services
    SUPABASE_URL: Optional[str] = None
    SUPABASE_KEY: Optional[str] = None

    # Redis / Celery
    REDIS_URL: str = Field(default="redis://localhost:6379/0")
    CELERY_BROKER_URL: Optional[str] = None
    CELERY_RESULT_BACKEND: Optional[str] = None

    # CORS
    CORS_ORIGINS: List[str] = Field(default_factory=lambda: [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ])

    def derive_celery_urls_from_redis(self) -> None:
        if self.CELERY_BROKER_URL is None or self.CELERY_RESULT_BACKEND is None:
            parsed = urlparse(self.REDIS_URL)
            # Default DB index if missing
            try:
                path_db = parsed.path or "/0"
                current_db = int(path_db.lstrip("/"))
            except ValueError:
                current_db = 0

            def with_db(db_index: int) -> str:
                return urlunparse(parsed._replace(path=f"/{db_index}"))

            if self.CELERY_BROKER_URL is None:
                # Prefer next DB index for isolation
                self.CELERY_BROKER_URL = with_db(current_db + 1)
            if self.CELERY_RESULT_BACKEND is None:
                # Prefer next-next DB index
                self.CELERY_RESULT_BACKEND = with_db(current_db + 2)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    settings = Settings()
    # Normalize CORS_ORIGINS if provided as a JSON-like string
    if isinstance(settings.CORS_ORIGINS, str):
        # Allow comma-separated simple string as a fallback
        raw = settings.CORS_ORIGINS.strip()
        if raw.startswith("[") and raw.endswith("]"):
            try:
                import json
                settings.CORS_ORIGINS = json.loads(raw)
            except (json.JSONDecodeError, ValidationError):
                settings.CORS_ORIGINS = ["http://localhost:3000", "http://127.0.0.1:3000"]
        else:
            settings.CORS_ORIGINS = [s.strip() for s in raw.split(",") if s.strip()]
    settings.derive_celery_urls_from_redis()
    return settings

