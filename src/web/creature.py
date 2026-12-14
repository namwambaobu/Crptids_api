from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.schema.creature import (
    CreatureResponse,
    CreatureCreate,
    CreaturePatch,
    CreatureUpdate,
)

from src.database.connection import get_db
import src.service.creature as creature_service

import logging


logger = logging.getLogger(__name__)


router = APIRouter(prefix="/creature", tags=["Creatures"])


@router.get("/top")
def creature_top():
    return "Creature top here"


@router.get("/", response_model=list[CreatureResponse])
def get_creatures(db: Session = Depends(get_db)):
    return creature_service.get_all_creatures(db)


@router.get("/{creature_id}", response_model=CreatureResponse)
def get_creature(creature_id: int, db: Session = Depends(get_db)):
    logger.info("Fetching creature with ID: %s", creature_id)
    creature = creature_service.get_creature_by_id(db, creature_id)

    if not creature:
        logger.warning("Creature with ID %s was not found", creature_id)

        raise HTTPException(status_code=404, detail="Creature not found")

    logger.info("Successfully retrieved creature with ID: %s", creature_id)

    return creature


@router.post("/", response_model=CreatureResponse, status_code=201)
def create_creature(creature: CreatureCreate, db: Session = Depends(get_db)):

    logger.info("Creating creature: %s", creature.name)

    new_creature = creature_service.create_creature(db, creature)

    logger.info("Creature created successfully. ID: %s", new_creature.id)

    return new_creature


@router.put("/{creature_id}", response_model=CreatureResponse)
def update_creature(
    creature_id: int, creature: CreatureUpdate, db: Session = Depends(get_db)
):
    return creature_service.update_creature(db, creature_id, creature)


@router.patch("/{creature_id}", response_model=CreatureResponse)
def patch_creature(
    creature_id: int, creature: CreaturePatch, db: Session = Depends(get_db)
):
    return creature_service.patch_creature(db, creature_id, creature)


@router.delete("/{creature_id}", status_code=204)
def delete_creature(creature_id: int, db: Session = Depends(get_db)):
    creature_service.delete_creature(db, creature_id)


##
