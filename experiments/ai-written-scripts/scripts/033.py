# packages: mcp
# task: MCP server with tools and resources, tested in memory
import asyncio

from mcp.server.fastmcp import FastMCP
from mcp.shared.memory import create_connected_server_and_client_session

server = FastMCP("notes")
NOTES: dict[str, str] = {}


@server.tool()
def add_note(title: str, body: str) -> str:
    """Save a note."""
    NOTES[title] = body
    return f"saved {title}"


@server.tool()
def search(term: str) -> list[str]:
    """Search note titles by text."""
    return [t for t, b in NOTES.items() if term in b]


@server.resource("notes://{title}")
def read_note(title: str) -> str:
    return NOTES.get(title, "missing")


@server.prompt()
def summarize(title: str) -> str:
    return f"Summarize the note: {NOTES.get(title, '')}"


async def main():
    async with create_connected_server_and_client_session(server._mcp_server) as client:
        await client.initialize()
        tools = await client.list_tools()
        print([t.name for t in tools.tools])
        print((await client.call_tool("add_note", {"title": "a", "body": "buy milk"})).content[0].text)
        result = await client.call_tool("search", {"term": "milk"})
        print([c.text for c in result.content])
        res = await client.read_resource("notes://a")
        print(res.contents[0].text)
        prompt = await client.get_prompt("summarize", {"title": "a"})
        print(prompt.messages[0].content.text)


asyncio.run(main())
