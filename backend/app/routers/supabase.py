from __future__ import annotations

from typing import Optional

import httpx
from fastapi import APIRouter, Depends, HTTPException, status

from ..deps import supabase_dep


router = APIRouter(prefix="/supabase", tags=["supabase"])


@router.get("/healthz")
async def supabase_healthz(client: Optional[object] = Depends(supabase_dep)) -> dict:
    if client is None:
        # Supabase is not configured
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="supabase_not_configured")

    # Try the public Auth health endpoint as the most lightweight check
    try:
        # Client does not expose health; use raw HTTP GET to /auth/v1/health
        # Extract base URL from client if possible, otherwise fall back to settings via env on server side
        base_url = getattr(client, "rest_url", None) or getattr(client, "_storage", None)
        # supabase-py exposes .rest_url like: https://PROJECT.supabase.co/rest/v1
        # We need the project base: https://PROJECT.supabase.co
        project_base = None
        if isinstance(base_url, str) and "/rest/v1" in base_url:
            project_base = base_url.split("/rest/v1", 1)[0]
        elif isinstance(base_url, str):
            # Best effort if rest_url isn't present
            project_base = base_url.rstrip("/")

        if not project_base:
            # As a fallback, try using client.auth._auth_url if available
            auth_url = getattr(getattr(client, "auth", None), "_auth_url", None)
            if isinstance(auth_url, str):
                # auth_url is usually .../auth/v1
                project_base = auth_url.rsplit("/auth/v1", 1)[0]

        if not project_base:
            raise RuntimeError("cannot_determine_supabase_base_url")

        health_url = f"{project_base}/auth/v1/health"
        async with httpx.AsyncClient(timeout=5.0) as http:
            r = await http.get(health_url)
            if r.status_code == 200:
                data = r.json()
                # Example: {"status": "healthy"}
                return {"status": "ok", "auth": data}
            raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail={
                "error": "supabase_auth_unhealthy",
                "code": r.status_code,
                "body": r.text,
            })
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(exc))


