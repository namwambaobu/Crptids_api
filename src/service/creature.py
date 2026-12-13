from src.schema.creature import CreatureResponse, CreatureCreate
from src.fake.creature import _creatures
from fastapi import HTTPException


def get_all() -> list[CreatureResponse]:
    return _creatures


def get_one(id: int) -> CreatureResponse:
    for _creature in _creatures:
        if _creature.id == id:
            return _creature

    raise HTTPException(status_code=404, detail="Creature not found")


def get_one_by_name(name: str) -> CreatureResponse:
    for _creature in _creatures:
        if _creature.name.lower() == name.lower():
            return _creature

    raise HTTPException(status_code=404, detail="Creature not found")


# The following are nonfunctional for now,
# so they just act like they work, without modifying
# the actual fake _creatures list:
def create(creature: CreatureCreate) -> CreatureCreate:
    """Add a creature"""
    return creature


def modify(creature: CreatureCreate) -> CreatureCreate:
    """Partially modify a creature"""
    return creature


def replace(creature: CreatureCreate) -> CreatureCreate:
    """Completely replace a creature"""
    return creature


def delete(name: str):
    """Delete a creature; return None if it existed"""
    return None
