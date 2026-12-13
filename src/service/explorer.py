from src.schema.explorer import ExplorerCreate
from src.model.explorer import Explorer
from sqlalchemy.orm import Session


def get_all_explorers(db: Session):
    return db.query(Explorer).all()


def get_explorer_by_id(db: Session, explorer_id: int):
    return db.query(Explorer).filter(Explorer.id == explorer_id).first()


def create_explorer(db: Session, explorer: ExplorerCreate):
    db_explorer = Explorer(**explorer.model_dump())

    db.add(db_explorer)
    db.commit()
    db.refresh(db_explorer)

    return db_explorer


def delete_explorer(db: Session, explorer_id: int):
    explorer = get_explorer_by_id(db, explorer_id)

    if explorer:
        db.delete(explorer)
        db.commit()

    return explorer
