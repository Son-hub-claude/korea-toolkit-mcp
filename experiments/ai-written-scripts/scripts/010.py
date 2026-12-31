# packages: httpx
# task: make concurrent async HTTP requests
import asyncio

import httpx


def handler(request: httpx.Request) -> httpx.Response:
    item_id = request.url.path.rsplit("/", 1)[-1]
    if item_id == "3":
        return httpx.Response(404, json={"error": "not found"})
    return httpx.Response(200, json={"id": int(item_id), "q": request.url.params.get("q")})


async def fetch(client, i):
    try:
        r = await client.get(f"/items/{i}", params={"q": "demo"})
        r.raise_for_status()
        return r.json()
    except httpx.HTTPStatusError as exc:
        return {"id": i, "status": exc.response.status_code}


async def main():
    transport = httpx.MockTransport(handler)
    timeout = httpx.Timeout(5.0, connect=2.0)
    async with httpx.AsyncClient(transport=transport, base_url="https://api.test", timeout=timeout) as client:
        results = await asyncio.gather(*(fetch(client, i) for i in range(1, 6)))
    for r in results:
        print(r)


asyncio.run(main())
