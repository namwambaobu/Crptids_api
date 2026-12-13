from pydantic import BaseModel, ConfigDict, Field

from src.schema.relationships import CreatureSummary


class ExplorerBase(BaseModel):
    name: str
    country: str
    description: str


class ExplorerCreate(ExplorerBase):
    pass


class ExplorerUpdate(ExplorerBase):
    pass


class ExplorerPatch(BaseModel):
    name: str | None = None
    country: str | None = None
    description: str | None = None


class ExplorerResponse(ExplorerBase):
    id: int
    creatures: list[CreatureSummary] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)
