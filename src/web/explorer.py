from fastapi import APIRouter
from src.schema.explorer import ExplorerResponse, ExplorerCreate
import src.service.explorer as service

router = APIRouter(prefix="/explorer", tags=["Explorer"])


@router.get("/top")
def explorer_top():
    return "Explorer top here"


@router.get("/")
def get_all() -> list[ExplorerResponse]:
    return service.get_all()


@router.get("/id/{id}")
def get_one(id: int) -> ExplorerResponse:
    return service.get_one(id)


@router.get("/name/{name}")
def get_one_by_name(name: str) -> ExplorerResponse:
    return service.get_one_by_name(name)


# all the remaining endpoints do nothing yet:
@router.post("/")
def create(explorer: ExplorerCreate) -> ExplorerCreate:
    return service.create(explorer)


@router.patch("/")
def modify(explorer: ExplorerCreate) -> ExplorerCreate:
    return service.modify(explorer)


@router.put("/")
def replace(explorer: ExplorerCreate) -> ExplorerCreate:
    return service.replace(explorer)


@router.delete("/{name}")
def delete(name: str):
    return None
