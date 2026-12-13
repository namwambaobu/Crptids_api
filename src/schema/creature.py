from pydantic import BaseModel


class CreatureBase(BaseModel):
    name: str
    country: str
    area: str
    description: str
    aka: str


class CreatureCreate(CreatureBase):
    pass


class CreatureResponse(CreatureBase):
    id: int
