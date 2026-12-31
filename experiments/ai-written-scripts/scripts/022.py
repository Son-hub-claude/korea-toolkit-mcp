# packages: websockets
# task: websocket echo and broadcast server with clients
import asyncio
import json

from websockets.asyncio.client import connect
from websockets.asyncio.server import broadcast, serve

CLIENTS = set()


async def handler(websocket):
    CLIENTS.add(websocket)
    try:
        async for message in websocket:
            data = json.loads(message)
            broadcast(CLIENTS, json.dumps({"from": data["user"], "text": data["text"]}))
    finally:
        CLIENTS.discard(websocket)


async def main():
    async with serve(handler, "127.0.0.1", 0) as server:
        port = server.sockets[0].getsockname()[1]
        uri = f"ws://127.0.0.1:{port}"
        async with connect(uri) as alice, connect(uri) as bob:
            await asyncio.sleep(0.1)
            await alice.send(json.dumps({"user": "alice", "text": "hi"}))
            print("alice got", await alice.recv())
            print("bob got", await bob.recv())
            await bob.send(json.dumps({"user": "bob", "text": "hello"}))
            reply = await asyncio.wait_for(alice.recv(), timeout=2)
            print("alice got", reply)
    print("server closed")


asyncio.run(main())
