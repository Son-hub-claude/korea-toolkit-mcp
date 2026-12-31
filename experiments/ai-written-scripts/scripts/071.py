# packages: fastmcp
# task: build an MCP server with FastMCP
import asyncio

from fastmcp import Client, Context, FastMCP

mcp = FastMCP("calculator", instructions="Math helpers")


@mcp.tool
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


@mcp.tool
async def factorial(n: int, ctx: Context) -> int:
    """Compute a factorial."""
    await ctx.info(f"computing {n}!")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


@mcp.resource("config://version")
def version() -> str:
    return "1.0.0"


@mcp.resource("greet://{name}")
def greet(name: str) -> str:
    return f"Hello, {name}!"


@mcp.prompt
def explain(topic: str) -> str:
    return f"Explain {topic} simply."


async def main():
    async with Client(mcp) as client:
        print([t.name for t in await client.list_tools()])
        print((await client.call_tool("add", {"a": 2, "b": 3})).data)
        print((await client.call_tool("factorial", {"n": 5})).data)
        print((await client.read_resource("config://version"))[0].text)
        print((await client.read_resource("greet://Sam"))[0].text)
        prompt = await client.get_prompt("explain", {"topic": "recursion"})
        print(prompt.messages[0].content.text)


asyncio.run(main())
