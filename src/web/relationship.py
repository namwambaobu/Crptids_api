from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.database.connection import get_db
from src.service import relationship as relationship_service


router = APIRouter(prefix="/relationships", tags=["Relationships"])


@router.post("/creatures/{creature_id}/explorers/{explorer_id}")
def assign_explorer(creature_id: int, explorer_id: int, db: Session = Depends(get_db)):
    relationship_service.assign_explorer(db, creature_id, explorer_id)

    return {"message": "Explorer successfully assigned to creature"}


@router.delete("/creatures/{creature_id}/explorers/{explorer_id}")
def remove_explorer(creature_id: int, explorer_id: int, db: Session = Depends(get_db)):
    relationship_service.remove_explorer(db, creature_id, explorer_id)

    return {"message": "Explorer successfully removed from creature"}
