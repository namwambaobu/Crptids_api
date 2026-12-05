from fastapi import APIRouter

router = APIRouter(prefix="/creature")


@router.get("/top")
def get_all():
    return "Creature top here"
