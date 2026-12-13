from fastapi import Request
from fastapi.responses import JSONResponse

from src.exceptions import (
    CreatureNotFoundError,
    ExplorerNotFoundError,
    RelationshipAlreadyExistsError,
    RelationshipNotFoundError,
)


async def creature_not_found_handler(request: Request, exc: CreatureNotFoundError):
    return JSONResponse(status_code=404, content={"detail": str(exc)})


async def explorer_not_found_handler(request: Request, exc: ExplorerNotFoundError):
    return JSONResponse(status_code=404, content={"detail": str(exc)})


async def relationship_exists_handler(
    request: Request, exc: RelationshipAlreadyExistsError
):
    return JSONResponse(status_code=409, content={"detail": str(exc)})


async def relationship_not_found_handler(
    request: Request, exc: RelationshipNotFoundError
):
    return JSONResponse(status_code=404, content={"detail": str(exc)})
