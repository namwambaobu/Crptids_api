from sqlalchemy.orm import Session

from src.model.creature import Creature
from src.model.explorer import Explorer

from src.exceptions import (
    CreatureNotFoundError,
    ExplorerNotFoundError,
    RelationshipAlreadyExistsError,
    RelationshipNotFoundError,
)


def assign_explorer(db: Session, creature_id: int, explorer_id: int):
    creature = db.get(Creature, creature_id)

    if not creature:
        raise CreatureNotFoundError(f"Creature with ID {creature_id} not found")

    explorer = db.get(Explorer, explorer_id)

    if not explorer:
        raise ExplorerNotFoundError(f"Explorer with ID {explorer_id} not found")

    if explorer in creature.explorers:
        raise RelationshipAlreadyExistsError(
            "Explorer is already assigned to this creature"
        )

    creature.explorers.append(explorer)

    db.commit()
    db.refresh(creature)

    return creature


def remove_explorer(db: Session, creature_id: int, explorer_id: int):
    creature = db.get(Creature, creature_id)

    if not creature:
        raise CreatureNotFoundError(f"Creature with ID {creature_id} not found")

    explorer = db.get(Explorer, explorer_id)

    if not explorer:
        raise ExplorerNotFoundError(f"Explorer with ID {explorer_id} not found")

    if explorer not in creature.explorers:
        raise RelationshipNotFoundError(
            "Relationship between creature and explorer does not exist"
        )

    creature.explorers.remove(explorer)

    db.commit()
    db.refresh(creature)

    return creature
