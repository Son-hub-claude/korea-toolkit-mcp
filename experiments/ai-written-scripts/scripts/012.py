# packages: starlette httpx
# task: build a small Starlette API with middleware
import contextlib

from starlette.applications import Starlette
from starlette.middleware import Middleware
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import JSONResponse, PlainTextResponse
from starlette.routing import Route
from starlette.testclient import TestClient


@contextlib.asynccontextmanager
async def lifespan(app):
    app.state.items = {}
    yield


async def home(request):
    return PlainTextResponse("hello")


async def create_item(request):
    data = await request.json()
    items = request.app.state.items
    item_id = len(items) + 1
    items[item_id] = data
    return JSONResponse({"id": item_id, **data}, status_code=201)


async def get_item(request):
    item = request.app.state.items.get(request.path_params["item_id"])
    return JSONResponse(item) if item else JSONResponse({"error": "missing"}, status_code=404)


app = Starlette(
    routes=[
        Route("/", home),
        Route("/items", create_item, methods=["POST"]),
        Route("/items/{item_id:int}", get_item),
    ],
    middleware=[Middleware(CORSMiddleware, allow_origins=["*"])],
    lifespan=lifespan,
)

with TestClient(app) as client:
    print(client.get("/").text)
    print(client.post("/items", json={"name": "pen"}).json())
    print(client.get("/items/1").json())
    print(client.get("/items/9").status_code)
