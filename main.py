from fastapi import FastAPI
from src.web import creature, explorer

app = FastAPI(title="Cryptids API")

app.include_router(explorer.router)
app.include_router(creature.router)


@app.get("/")
def get_status():
    return {"Status": "OK"}
