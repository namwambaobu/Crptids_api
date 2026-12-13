from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship

from src.database.connection import Base
from src.model.relationship import creature_explorers


class Explorer(Base):
    __tablename__ = "explorers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    country = Column(String, nullable=False)
    description = Column(Text, nullable=False)

    creatures = relationship(
        "Creature", secondary=creature_explorers, back_populates="explorers"
    )
