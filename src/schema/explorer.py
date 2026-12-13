from pydantic import BaseModel, ConfigDict


class ExplorerBase(BaseModel):
    name: str
    country: str
    description: str


class ExplorerCreate(ExplorerBase):
    pass


class ExplorerUpdate(BaseModel):
    name: str
    country: str
    description: str


class ExplorerPatch(BaseModel):
    name: str | None = None
    country: str | None = None
    description: str | None = None


class ExplorerResponse(ExplorerBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
