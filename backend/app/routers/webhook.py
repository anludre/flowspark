from __future__ import annotations

from fastapi import APIRouter, Response, status

router = APIRouter()


@router.post("/webhook", status_code=status.HTTP_200_OK)
async def webhook() -> Response:
    return Response(status_code=status.HTTP_200_OK)

