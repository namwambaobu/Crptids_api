from sqlalchemy import Column, Integer, String, Text
from src.database.connection import Base


class Creature(Base):
    __tablename__ = "creatures"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    country = Column(String, nullable=False)
    area = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    aka = Column(String, nullable=False)
