from src.schema.creature import CreatureResponse, CreatureCreate
from src.fake.creature import _creatures
from sqlalchemy.orm import Session
from src.model.creature import Creature


def get_all() -> list[CreatureResponse]:
    return _creatures


def get_all_creatures(db: Session):
    return db.query(Creature).all()


def get_creature_by_id(db: Session, creature_id: int):
    return db.query(Creature).filter(Creature.id == creature_id).first()


def create_creature(db: Session, creature: CreatureCreate):
    db_creature = Creature(**creature.model_dump())

    db.add(db_creature)
    db.commit()
    db.refresh(db_creature)

    return db_creature


def delete_creature(db: Session, creature_id: int):
    creature = get_creature_by_id(db, creature_id)

    if creature:
        db.delete(creature)
        db.commit()

    return creature


def replace(creature: CreatureCreate) -> CreatureCreate:
    """Completely replace a creature"""
    return creature


def update_creature(db: Session, creature_id: int, creature_data):
    creature = get_creature_by_id(db, creature_id)

    if not creature:
        return None

    for key, value in creature_data.model_dump().items():
        setattr(creature, key, value)

    db.commit()
    db.refresh(creature)

    return creature


def patch_creature(db: Session, creature_id: int, creature_data):
    creature = get_creature_by_id(db, creature_id)

    if not creature:
        return None

    updates = creature_data.model_dump(exclude_unset=True)

    for key, value in updates.items():
        setattr(creature, key, value)

    db.commit()
    db.refresh(creature)

    return creature


def delete(name: str):
    """Delete a creature; return None if it existed"""
    return None
