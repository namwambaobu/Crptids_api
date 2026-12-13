from fastapi import APIRouter, HTTPException, Depends
from src.schema.creature import CreatureResponse, CreatureCreate
from src.database.connection import get_db
from sqlalchemy.orm import Session
import src.service.creature as creature_service


router = APIRouter(prefix="/creature", tags=["Creatures"])


@router.get("/top")
def creature_top():
    return "Creature top here"


@router.get("/", response_model=list[CreatureResponse])
def get_creatures(db: Session = Depends(get_db)):
    return creature_service.get_all_creatures(db)


@router.get("/{creature_id}", response_model=CreatureResponse)
def get_creature(creature_id: int, db: Session = Depends(get_db)):
    creature = creature_service.get_creature_by_id(db, creature_id)

    if not creature:
        raise HTTPException(status_code=404, detail="Creature not found")

    return creature


@router.post("/", response_model=CreatureResponse, status_code=201)
def create_creature(creature: CreatureCreate, db: Session = Depends(get_db)):
    return creature_service.create_creature(db, creature)


@router.delete("/{creature_id}")
def delete_creature(creature_id: int, db: Session = Depends(get_db)):
    creature = creature_service.delete_creature(db, creature_id)

    if not creature:
        raise HTTPException(status_code=404, detail="Creature not found")

    return {"message": "Creature deleted successfully"}
