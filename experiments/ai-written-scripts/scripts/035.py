# packages: typer
# task: CLI app with subcommands using Typer
from enum import Enum
from pathlib import Path
from typing import Annotated, Optional

import typer
from typer.testing import CliRunner

app = typer.Typer(help="File utilities")


class Unit(str, Enum):
    bytes = "bytes"
    kb = "kb"


@app.command()
def create(name: str, lines: Annotated[int, typer.Option("--lines", "-n", min=1)] = 3):
    """Create a sample file."""
    Path(name).write_text("hello\n" * lines)
    typer.secho(f"created {name}", fg=typer.colors.GREEN)


@app.command()
def size(path: Annotated[Path, typer.Argument(exists=True)], unit: Unit = Unit.bytes,
         label: Optional[str] = None):
    """Show a file size."""
    n = path.stat().st_size
    value = n if unit is Unit.bytes else n / 1024
    typer.echo(f"{label or path.name}: {value} {unit.value}")


if __name__ == "__main__":
    runner = CliRunner()
    for args in (["create", "a.txt", "-n", "5"], ["size", "a.txt"],
                 ["size", "a.txt", "--unit", "kb"], ["size", "nope"], ["--help"]):
        result = runner.invoke(app, args)
        print(result.exit_code, result.output)
