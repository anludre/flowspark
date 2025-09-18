from __future__ import annotations

from typing import Optional

try:
    from supabase import Client, create_client
except Exception:  # pragma: no cover - library may be missing in some envs
    Client = object  # type: ignore
    def create_client(*args, **kwargs):  # type: ignore
        raise RuntimeError("supabase library not installed")

from .settings import get_settings


def create_supabase_client() -> Optional[Client]:  # type: ignore[name-defined]
    settings = get_settings()
    if not settings.SUPABASE_URL or not settings.SUPABASE_KEY:
        return None
    try:
        return create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)  # type: ignore[misc]
    except Exception:
        # Fail soft: return None if client cannot be created
        return None

