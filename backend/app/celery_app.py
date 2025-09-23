# app/celery_app.py
from __future__ import annotations
from celery import Celery
from .settings import get_settings

def create_celery_app() -> Celery:
    settings = get_settings()
    app = Celery(
        "flowspark",
        broker=settings.CELERY_BROKER_URL,
        backend=settings.CELERY_RESULT_BACKEND,
        include=["app.tasks.ping"],  # тут только строка-путь, БЕЗ импорта
    )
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
    # Дополнительно можно использовать автодискавер,
    # если будут другие пакеты с tasks.py:
    # app.autodiscover_tasks(packages=["app"])
    return app

celery_app = create_celery_app()