from src.database.connection import Base, engine

# Import models so SQLAlchemy registers the tables
from src.model.creature import Creature
from src.model.explorer import Explorer

__all__ = ["Creature", "Explorer"]


def init_db():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    init_db()
