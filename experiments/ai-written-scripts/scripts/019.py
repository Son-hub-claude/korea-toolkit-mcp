# packages: rich
# task: pretty terminal output with tables and progress
import time

from rich import box
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.progress import track
from rich.syntax import Syntax
from rich.table import Table
from rich.tree import Tree

console = Console()
console.rule("[bold blue]Server Status")

table = Table(title="Services", box=box.ROUNDED)
table.add_column("Name", style="cyan")
table.add_column("Status")
table.add_column("Latency", justify="right")
for name, ok, ms in [("api", True, 12), ("db", True, 3), ("cache", False, 0)]:
    table.add_row(name, "[green]up" if ok else "[red]down", f"{ms} ms")
console.print(table)

for _ in track(range(20), description="Checking..."):
    time.sleep(0.02)

tree = Tree("project")
src = tree.add("src")
src.add("main.py")
tree.add("README.md")
console.print(tree)

console.print(Panel.fit("All checks complete", title="Info"))
console.print(Syntax("def hi():\n    return 1", "python", line_numbers=True))
console.print(Markdown("## Notes\n- one\n- two"))
console.log("done")
