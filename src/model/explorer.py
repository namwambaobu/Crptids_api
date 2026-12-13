from sqlalchemy import Column, Integer, String, Text
from src.database.connection import Base


class Explorer(Base):
    __tablename__ = "explorers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    country = Column(String, nullable=False)
    description = Column(Text, nullable=False)
