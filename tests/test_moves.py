"""Region moves: `apps.moves` and `databases.moves` (read-only) and `move_job_id` on the status."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any
from urllib.parse import parse_qs, urlparse

import pytest

from vertracloud import NotFoundError, VertraClient, errcodes
from vertracloud.resources.moves import ResourceMovesResource

from .fake_transport import FakeTransport

ID = "11111111-1111-1111-1111-111111111111"
MOVE = "44444444-4444-4444-4444-444444444444"

PICKERS: list[tuple[str, Callable[[VertraClient], ResourceMovesResource]]] = [
    ("apps", lambda c: c.apps.moves),
    ("databases", lambda c: c.databases.moves),
]


def _move() -> dict[str, Any]:
    return {
        "id": MOVE,
        "resource_id": ID,
        "resource_type": "app",
        "origin": "user",
        "from_region": "ny",
        "to_region": "sp",
        "status": "running",
        "phase": "copying",
        "progress": {"percent": 40},
        "created_at": "2026-12-03T12:00:00.000Z",
    }


@pytest.mark.parametrize(("domain", "pick"), PICKERS)
def test_list_sends_limit_and_workspace(domain: str, pick: Callable[[VertraClient], ResourceMovesResource]) -> None:
    transport = FakeTransport()
    transport.queue_json({"response": [_move()]})
    moves = pick(VertraClient(api_key="k", transport=transport)).list(ID, limit=3, workspace_id="ws-1")
    call = transport.calls[0]
    assert call.method == "GET"
    assert call.path == f"/v1/{domain}/{ID}/moves"
    assert parse_qs(urlparse(call.url).query) == {"limit": ["3"], "workspace_id": ["ws-1"]}
    assert moves[0]["status"] == "running"


@pytest.mark.parametrize(("domain", "pick"), PICKERS)
def test_list_omits_optional_query(domain: str, pick: Callable[[VertraClient], ResourceMovesResource]) -> None:
    transport = FakeTransport()
    transport.queue_json({"response": []})
    assert pick(VertraClient(api_key="k", transport=transport)).list(ID) == []
    assert urlparse(transport.calls[0].url).query == ""


@pytest.mark.parametrize(("domain", "pick"), PICKERS)
def test_get_reads_one_move(domain: str, pick: Callable[[VertraClient], ResourceMovesResource]) -> None:
    transport = FakeTransport()
    transport.queue_json({"response": _move()})
    move = pick(VertraClient(api_key="k", transport=transport)).get(ID, MOVE)
    assert transport.calls[0].path == f"/v1/{domain}/{ID}/moves/{MOVE}"
    assert move["id"] == MOVE
    assert move["phase"] == "copying"


@pytest.mark.parametrize(("domain", "pick"), PICKERS)
def test_get_of_another_resource_is_not_found(
    domain: str, pick: Callable[[VertraClient], ResourceMovesResource]
) -> None:
    transport = FakeTransport()
    transport.queue_error(404, errcodes.MOVE_NOT_FOUND, message="not found")
    with pytest.raises(NotFoundError) as caught:
        pick(VertraClient(api_key="k", transport=transport)).get(ID, MOVE)
    assert caught.value.code == errcodes.MOVE_NOT_FOUND


def test_status_carries_move_job_id_next_to_restore_job_id() -> None:
    transport = FakeTransport()
    transport.queue_json({"response": {"id": ID, "move_job_id": MOVE, "restore_job_id": None}})
    status = VertraClient(api_key="k", transport=transport).databases.status(ID)
    assert status["move_job_id"] == MOVE
    assert status["restore_job_id"] is None
