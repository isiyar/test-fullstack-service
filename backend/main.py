from fastapi import APIRouter, FastAPI
from pydantic import BaseModel


app = FastAPI()

api_router = APIRouter(prefix="/api")


class Item(BaseModel):
    name: str
    price: float


@api_router.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}


@api_router.post("/items")
def create_item(item: Item):
    return {"received": item}


app.include_router(api_router)
