from pydantic import BaseModel, ConfigDict


class CreatureSummary(BaseModel):
    id: int
    name: str
    country: str
    area: str

    model_config = ConfigDict(from_attributes=True)


class ExplorerSummary(BaseModel):
    id: int
    name: str
    country: str

    model_config = ConfigDict(from_attributes=True)
