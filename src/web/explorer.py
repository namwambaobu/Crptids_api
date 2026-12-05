from fastapi import APIRouter
from src.model.explorer import Explorer
import src.service.explorer as service

router = APIRouter(prefix="/explorer")


@router.get("/top")
def explorer_top():
    return "Explorer top here"


@router.get("/")
def get_all() -> list[Explorer]:
    return service.get_all()


@router.get("/id/{id}")
def get_one(id: int) -> Explorer:
    return service.get_one(id)


@router.get("/name/{name}")
def get_one_by_name(name: str) -> Explorer:
    return service.get_one_by_name(name)


# all the remaining endpoints do nothing yet:
@router.post("/")
def create(explorer: Explorer) -> Explorer:
    return service.create(explorer)


@router.patch("/")
def modify(explorer: Explorer) -> Explorer:
    return service.modify(explorer)


@router.put("/")
def replace(explorer: Explorer) -> Explorer:
    return service.replace(explorer)


@router.delete("/{name}")
def delete(name: str):
    return None
