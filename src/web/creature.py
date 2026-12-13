from fastapi import APIRouter
from src.schema.creature import CreatureResponse, CreatureCreate
import src.service.creature as service


router = APIRouter(prefix="/creature", tags=["Creatures"])


@router.get("/top")
def creature_top():
    return "Creature top here"


@router.get("/")
def get_all() -> list[CreatureResponse]:
    return service.get_all()


@router.get("/id/{id}")
def get_one(id: int) -> CreatureResponse:
    return service.get_one(id)


@router.get("/name/{name}")
def get_one_by_name(name: str) -> CreatureResponse:
    return service.get_one_by_name(name)


# all the remaining endpoints do nothing yet:
@router.post("/")
def create(creature: CreatureCreate) -> CreatureCreate:
    return service.create(creature)


@router.patch("/")
def modify(creature: CreatureCreate) -> CreatureCreate:
    return service.modify(creature)


@router.put("/")
def replace(creature: CreatureCreate) -> CreatureCreate:
    return service.replace(creature)


@router.delete("/{name}")
def delete(name: str):
    return service.delete(name)
