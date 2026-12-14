from fastapi import FastAPI

from src.database.connection import Base, engine
from src.logging_config import setup_logging
# Import models so SQLAlchemy registers the tables

# Import routers
from src.web import creature, explorer, relationship

from src.exceptions import (
    CreatureNotFoundError,
    ExplorerNotFoundError,
    RelationshipAlreadyExistsError,
    RelationshipNotFoundError,
)

from src.handlers.exception_handlers import (
    creature_not_found_handler,
    explorer_not_found_handler,
    relationship_exists_handler,
    relationship_not_found_handler,
)


# Create database tables
Base.metadata.create_all(bind=engine)
setup_logging()

# Initialize FastAPI
app = FastAPI(
    title="Cryptids API",
    description="An API for exploring cryptids and their explorers.",
    version="1.0.0",
)

app.add_exception_handler(CreatureNotFoundError, creature_not_found_handler)

app.add_exception_handler(ExplorerNotFoundError, explorer_not_found_handler)

app.add_exception_handler(RelationshipAlreadyExistsError, relationship_exists_handler)

app.add_exception_handler(RelationshipNotFoundError, relationship_not_found_handler)


# Register routers
app.include_router(creature.router)
app.include_router(explorer.router)
app.include_router(relationship.router)


@app.get("/")
def get_status():
    return {"Status": "OK"}


####
