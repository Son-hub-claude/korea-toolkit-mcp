# packages: fastapi httpx
# task: FastAPI CRUD app with dependency injection
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException, Query, status
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

db: dict[int, dict] = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    db[1] = {"title": "first", "done": False}
    yield
    db.clear()


app = FastAPI(title="Todos", lifespan=lifespan)


class Todo(BaseModel):
    title: str = Field(min_length=1)
    done: bool = False


def require_token(x_token: Annotated[str, Header()]):
    if x_token != "secret":
        raise HTTPException(status_code=401, detail="bad token")


@app.get("/todos")
def list_todos(limit: Annotated[int, Query(le=100)] = 10):
    return list(db.items())[:limit]


@app.post("/todos", status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_token)])
def create(todo: Todo):
    new_id = max(db, default=0) + 1
    db[new_id] = todo.model_dump()
    return {"id": new_id, **db[new_id]}


with TestClient(app) as client:
    print(client.get("/todos").json())
    print(client.post("/todos", json={"title": "x"}, headers={"X-Token": "secret"}).json())
    print(client.post("/todos", json={"title": ""}, headers={"X-Token": "secret"}).status_code)
    print(client.post("/todos", json={"title": "y"}, headers={"X-Token": "no"}).json())
