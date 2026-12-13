from fastapi import APIRouter, Depends, HTTPException
from src.schema.explorer import ExplorerResponse, ExplorerCreate
import src.service.explorer as explorer_service
from sqlalchemy.orm import Session
from src.database.connection import get_db

router = APIRouter(prefix="/explorer", tags=["Explorer"])


@router.get("/top")
def explorer_top():
    return "Explorer top here"


@router.get("/", response_model=list[ExplorerResponse])
def get_explorers(db: Session = Depends(get_db)):
    return explorer_service.get_all_explorers(db)


@router.get("/{explorer_id}", response_model=ExplorerResponse)
def get_explorer(explorer_id: int, db: Session = Depends(get_db)):
    explorer = explorer_service.get_explorer_by_id(db, explorer_id)

    if not explorer:
        raise HTTPException(status_code=404, detail="Explorer not found")

    return explorer


@router.post("/", response_model=ExplorerResponse, status_code=201)
def create_explorer(explorer: ExplorerCreate, db: Session = Depends(get_db)):
    return explorer_service.create_explorer(db, explorer)


@router.delete("/{explorer_id}")
def delete_explorer(explorer_id: int, db: Session = Depends(get_db)):
    explorer = explorer_service.delete_explorer(db, explorer_id)

    if not explorer:
        raise HTTPException(status_code=404, detail="Explorer not found")

    return {"message": "Explorer deleted successfully"}
