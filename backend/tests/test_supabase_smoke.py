from __future__ import annotations

import os

import pytest


@pytest.mark.smoke
def test_supabase_users_table_select():
    """
    Smoke-тест подключения к Supabase и доступности таблицы `users`.

    Условия успешности:
    - заданы переменные окружения SUPABASE_URL и SUPABASE_KEY
    - клиент Supabase успешно инициализируется
    - запрос SELECT к таблице `users` (limit 1) выполняется без исключений
    """
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_KEY")

    if not supabase_url or not supabase_key:
        pytest.skip("SUPABASE_URL/SUPABASE_KEY не заданы — пропускаю smoke-тест")

    # Импортируем здесь, чтобы избежать жёсткой зависимости при отсутствии пакета/конфига
    try:
        from backend.app.supabase_client import create_supabase_client  # type: ignore
    except Exception as exc:  # pragma: no cover
        pytest.skip(f"Не удалось импортировать клиент Supabase: {exc}")

    client = create_supabase_client()
    if client is None:
        pytest.skip("Supabase клиент не сконфигурирован — пропускаю smoke-тест")

    # Проверяем доступность таблицы `users` через PostgREST
    # Успешный вызов должен вернуть список (даже пустой), исключение — признак отсутствия таблицы/прав
    try:
        response = client.table("users").select("id").limit(1).execute()  # type: ignore[attr-defined]
    except Exception as exc:
        pytest.fail(f"Запрос к таблице 'users' завершился ошибкой: {exc}")

    # Базовая проверка структуры ответа
    data = getattr(response, "data", None)
    assert isinstance(data, list), "Ожидался список строк из таблицы 'users'"


