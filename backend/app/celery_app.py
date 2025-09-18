from __future__ import annotations

from celery import Celery

from .settings import get_settings


def create_celery_app() -> Celery:
    settings = get_settings()
    app = Celery(
        "flowspark",
        broker=settings.CELERY_BROKER_URL,
        backend=settings.CELERY_RESULT_BACKEND,
        include=["backend.tasks.ping"],
    )
    # Basic sane defaults
    app.conf.update(
        task_default_queue="default",
        task_acks_late=True,
        worker_prefetch_multiplier=1,
        task_serializer="json",
        accept_content=["json"],
        result_serializer="json",
        timezone="UTC",
        enable_utc=True,
    )
    return app


celery_app = create_celery_app()

