from src.schema.explorer import ExplorerResponse, ExplorerCreate
from src.fake.explorer import _explorers
from fastapi import HTTPException


def get_all() -> list[ExplorerResponse]:
    return _explorers


def get_one(id: int) -> ExplorerResponse:
    for explorer in _explorers:
        if explorer.id == id:
            return explorer

    raise HTTPException(status_code=404, detail="Explorer not found")


def get_one_by_name(name: str) -> ExplorerResponse:
    for _explorer in _explorers:
        if _explorer.name.lower() == name.lower():
            return _explorer

    raise HTTPException(status_code=404, detail="Explorer not found")


# The following are nonfunctional for now,
# so they just act like they work, without modifying
# the actual fake _explorers list:
def create(explorer: ExplorerCreate) -> ExplorerCreate:
    """Add an explorer"""
    return explorer


def modify(explorer: ExplorerCreate) -> ExplorerCreate:
    """Partially modify an explorer"""
    return explorer


def replace(explorer: ExplorerCreate) -> ExplorerCreate:
    """Completely replace an explorer"""
    return explorer


def delete(name: str) -> bool:
    """Delete an explorer; return None if it existed"""
    return None
