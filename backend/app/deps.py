from __future__ import annotations

from typing import Optional

from fastapi import Depends

from .supabase_client import create_supabase_client


async def supabase_dep() -> Optional[object]:
    # Factory may return None if not configured
    return create_supabase_client()

