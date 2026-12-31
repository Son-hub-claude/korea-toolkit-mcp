# packages: click
# task: command line todo tool
import json
from pathlib import Path

import click
from click.testing import CliRunner

DB = Path("todos.json")


def load():
    return json.loads(DB.read_text()) if DB.exists() else []


@click.group()
def cli():
    """Simple todo manager."""


@cli.command()
@click.argument("text")
@click.option("--priority", type=click.Choice(["low", "high"]), default="low", show_default=True)
def add(text, priority):
    items = load()
    items.append({"text": text, "priority": priority})
    DB.write_text(json.dumps(items))
    click.secho(f"added: {text}", fg="green")


@cli.command(name="list")
def list_():
    for i, item in enumerate(load(), 1):
        click.echo(f"{i}. [{item['priority']}] {item['text']}")


if __name__ == "__main__":
    DB.unlink(missing_ok=True)
    runner = CliRunner()
    for args in (["add", "write docs"], ["add", "fix bug", "--priority", "high"], ["list"], ["--help"]):
        result = runner.invoke(cli, args)
        click.echo(result.output)
