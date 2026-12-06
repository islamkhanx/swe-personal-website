from uuid import UUID

import psycopg
from fastapi import APIRouter, Depends, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.routing import APIRoute
from procrastinate.exceptions import ConnectorException

from .models import Edit, Submission
from .store import Conflict, MissingBoard
from .worker import store

PRIVATE = {"Cache-Control": "private, no-store"}


class PrivateRoute(APIRoute):
    def get_route_handler(self):
        handler = super().get_route_handler()

        async def handle(request):
            try:
                response = await handler(request)
            except HTTPException as exc:
                exc.headers = {**(exc.headers or {}), **PRIVATE}
                raise
            except RequestValidationError:
                raise HTTPException(422, "invalid_input", headers=PRIVATE) from None
            except MissingBoard:
                raise HTTPException(404, "not_found", headers=PRIVATE) from None
            except Conflict as exc:
                raise HTTPException(409, str(exc), headers=PRIVATE) from None
            except (psycopg.Error, ConnectorException):
                raise HTTPException(503, "unavailable", headers=PRIVATE) from None
            response.headers.update(PRIVATE)
            return response

        return handle


def build_router(require_account, get_boards=store):
    """Mount with a dependency that returns the verified account's stable string ID."""
    router = APIRouter(prefix="/api/video/storyboards", tags=["video-generation"], route_class=PrivateRoute)

    @router.post("", status_code=202)
    def create(body: Submission, owner: str = Depends(require_account), boards=Depends(get_boards)):
        return boards.create(owner, body)

    @router.get("")
    def history(owner: str = Depends(require_account), boards=Depends(get_boards)):
        return boards.list(owner)

    @router.get("/{board_id}")
    def get(board_id: UUID, owner: str = Depends(require_account), boards=Depends(get_boards)):
        return boards.get(owner, board_id)

    @router.put("/{board_id}/scenes/{number}")
    def edit(board_id: UUID, number: int, body: Edit, owner: str = Depends(require_account), boards=Depends(get_boards)):
        return boards.edit(owner, board_id, number, body)

    @router.post("/{board_id}/retry", status_code=202)
    def retry(board_id: UUID, owner: str = Depends(require_account), boards=Depends(get_boards)):
        return boards.retry(owner, board_id)

    return router
