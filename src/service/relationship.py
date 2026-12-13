from sqlalchemy.orm import Session

from src.model.creature import Creature
from src.model.explorer import Explorer


def assign_explorer(db: Session, creature_id: int, explorer_id: int):
    creature = db.get(Creature, creature_id)
    explorer = db.get(Explorer, explorer_id)

    if not creature or not explorer:
        return None

    if explorer not in creature.explorers:
        creature.explorers.append(explorer)

    db.commit()
    db.refresh(creature)

    return creature


def remove_explorer(db: Session, creature_id: int, explorer_id: int):
    creature = db.get(Creature, creature_id)
    explorer = db.get(Explorer, explorer_id)

    if not creature or not explorer:
        return None

    if explorer not in creature.explorers:
        return False

    creature.explorers.remove(explorer)

    db.commit()
    db.refresh(creature)

    return creature
