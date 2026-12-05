from fastapi import APIRouter
from src.model.creature import Creature
import src.service.creature as service


router = APIRouter(prefix="/creature")


@router.get("/top")
def creature_top():
    return "Creature top here"


@router.get("/")
def get_all() -> list[Creature]:
    return service.get_all()


@router.get("/id/{id}")
def get_one(id: int) -> Creature:
    return service.get_one(id)


@router.get("/name/{name}")
def get_one_by_name(name: str) -> Creature:
    return service.get_one_by_name(name)


# all the remaining endpoints do nothing yet:
@router.post("/")
def create(creature: Creature) -> Creature:
    return service.create(creature)


@router.patch("/")
def modify(creature: Creature) -> Creature:
    return service.modify(creature)


@router.put("/")
def replace(creature: Creature) -> Creature:
    return service.replace(creature)


@router.delete("/{name}")
def delete(name: str):
    return service.delete(name)
