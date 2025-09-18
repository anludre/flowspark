from __future__ import annotations

from backend.tasks.ping import ping


def test_ping_returns_pong() -> None:
    assert ping() == "pong"

