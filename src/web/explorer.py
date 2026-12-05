from fastapi import APIRouter

router = APIRouter(prefix="/explorer")


@router.get("/top")
def get_all():
    return "Explorer top here"
