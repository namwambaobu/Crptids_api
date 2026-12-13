from pydantic import BaseModel, ConfigDict, Field

from src.schema.relationships import ExplorerSummary


class CreatureBase(BaseModel):
    name: str
    country: str
    area: str
    description: str
    aka: str


class CreatureCreate(CreatureBase):
    pass


class CreatureUpdate(CreatureBase):
    pass


class CreaturePatch(BaseModel):
    name: str | None = None
    country: str | None = None
    area: str | None = None
    description: str | None = None
    aka: str | None = None


class CreatureResponse(CreatureBase):
    id: int
    explorers: list[ExplorerSummary] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)
