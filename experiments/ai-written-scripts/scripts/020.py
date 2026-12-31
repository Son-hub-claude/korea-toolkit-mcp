# packages: aiohttp
# task: aiohttp server and client
import asyncio

from aiohttp import ClientSession, ClientTimeout, web

routes = web.RouteTableDef()


@routes.get("/hello/{name}")
async def hello(request):
    return web.json_response({"hello": request.match_info["name"]})


@routes.post("/sum")
async def add(request):
    data = await request.json()
    return web.json_response({"sum": sum(data["values"])})


async def main():
    app = web.Application()
    app.add_routes(routes)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "127.0.0.1", 8765)
    await site.start()

    try:
        async with ClientSession("http://127.0.0.1:8765", timeout=ClientTimeout(total=5)) as session:
            async def get(name):
                async with session.get(f"/hello/{name}") as resp:
                    resp.raise_for_status()
                    return await resp.json()

            print(await asyncio.gather(*(get(n) for n in ["ann", "bo", "cy"])))
            async with session.post("/sum", json={"values": [1, 2, 3]}) as resp:
                print(resp.status, await resp.json())
    finally:
        await runner.cleanup()


asyncio.run(main())
