# packages: discord.py
# task: Discord bot with commands
import asyncio

import discord
from discord import app_commands
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"logged in as {bot.user}")


@bot.command(help="Check latency")
async def ping(ctx):
    await ctx.send(f"pong {round(bot.latency * 1000)}ms")


@bot.command()
async def add(ctx, a: int, b: int):
    await ctx.send(str(a + b))


@bot.tree.command(name="hello", description="Say hello")
@app_commands.describe(name="Who to greet")
async def hello(interaction: discord.Interaction, name: str):
    await interaction.response.send_message(f"Hello {name}!", ephemeral=True)


async def main():
    embed = discord.Embed(title="Status", description="All good", color=discord.Color.green())
    embed.add_field(name="Uptime", value="3h", inline=True)
    print(embed.to_dict())
    print("commands:", [c.name for c in bot.commands])
    print("slash:", [c.name for c in bot.tree.get_commands()])

    class FakeContext:
        async def send(self, message):
            print("would send:", message)

    await add.callback(FakeContext(), 2, 3)
    await bot.close()


asyncio.run(main())
