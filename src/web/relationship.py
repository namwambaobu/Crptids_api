from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.database.connection import get_db
from src.service import relationship as relationship_service


router = APIRouter(prefix="/relationships", tags=["Relationships"])


@router.post("/creatures/{creature_id}/explorers/{explorer_id}")
def assign_explorer(creature_id: int, explorer_id: int, db: Session = Depends(get_db)):
    result = relationship_service.assign_explorer(db, creature_id, explorer_id)

    if not result:
        raise HTTPException(status_code=404, detail="Creature or explorer not found")

    return {"message": "Explorer successfully assigned to creature"}


@router.delete("/creatures/{creature_id}/explorers/{explorer_id}")
def remove_explorer(creature_id: int, explorer_id: int, db: Session = Depends(get_db)):
    result = relationship_service.remove_explorer(db, creature_id, explorer_id)

    if result is None:
        raise HTTPException(status_code=404, detail="Creature or explorer not found")

    if result is False:
        raise HTTPException(status_code=404, detail="Relationship not found")

    return {"message": "Explorer successfully removed from creature"}
