from fastapi import FastAPI

from . import store
from .models import Notes

# build variant 2
app = FastAPI(title="Notes service", version="0.1.2")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/notess")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/notess")
def create(item: Notes):
    store.add(item.name)
    return item
