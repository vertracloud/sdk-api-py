"""`apps.moves` and `databases.moves` — read-only region moves (scopes `apps:read` / `databases:read`)."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from ..client import encode_path_param
from ..types import APIResourceMove

if TYPE_CHECKING:
    from ..client import VertraClient


class ResourceMovesResource:
    """Moves of one app or database to another region. Starting, previewing and canceling a move are done from the
    dashboard only: with an API key they fail with 403."""

    def __init__(self, client: VertraClient, domain: Literal["apps", "databases"]) -> None:
        self._c = client
        self._domain = domain

    def list(
        self, resource_id: str, *, limit: int | None = None, workspace_id: str | None = None
    ) -> list[APIResourceMove]:
        """GET /v1/{apps|databases}/:id/moves — scope `apps:read` / `databases:read`. Most recent first; `limit` is
        1 to 20 (default 5), anything else fails with `VALIDATION_ERROR`."""
        return self._c.request_json(
            "GET",
            f"/v1/{self._domain}/{encode_path_param(resource_id)}/moves",
            query={"limit": limit, "workspace_id": workspace_id},
        )

    def get(self, resource_id: str, move_id: str, *, workspace_id: str | None = None) -> APIResourceMove:
        """GET /v1/{apps|databases}/:id/moves/:move_id — same scope. `progress` is set while `running`; a move of
        another resource fails with `MOVE_NOT_FOUND` (404)."""
        return self._c.request_json(
            "GET",
            f"/v1/{self._domain}/{encode_path_param(resource_id)}/moves/{encode_path_param(move_id)}",
            query={"workspace_id": workspace_id},
        )
