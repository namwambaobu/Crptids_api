from sqlalchemy import Table, Column, ForeignKey, Integer

from src.database.connection import Base


creature_explorers = Table(
    "creature_explorers",
    Base.metadata,
    Column("creature_id", Integer, ForeignKey("creatures.id"), primary_key=True),
    Column("explorer_id", Integer, ForeignKey("explorers.id"), primary_key=True),
)
