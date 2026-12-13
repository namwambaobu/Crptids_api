from pydantic import BaseModel


class ExplorerBase(BaseModel):
    name: str
    country: str
    description: str


class ExplorerCreate(ExplorerBase):
    pass


class ExplorerResponse(ExplorerBase):
    id: int
