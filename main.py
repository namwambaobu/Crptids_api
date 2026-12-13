from fastapi import FastAPI

from src.database.connection import Base, engine

# Import models so SQLAlchemy registers the tables

# Import routers
from src.web import creature, explorer, relationship


# Create database tables
Base.metadata.create_all(bind=engine)


# Initialize FastAPI
app = FastAPI(
    title="Cryptids API",
    description="An API for exploring cryptids and their explorers.",
    version="1.0.0",
)


# Register routers
app.include_router(creature.router)
app.include_router(explorer.router)
app.include_router(relationship.router)


@app.get("/")
def get_status():
    return {"Status": "OK"}
