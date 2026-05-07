from __future__ import annotations

from rich import box
from rich.console import Console
from rich.table import Table

from .runner import EvalResult

console = Console()


def print_results(results: list[EvalResult], suite_name: str) -> None:
    passed = sum(1 for r in results if r.scorer_result.passed)
    total = len(results)

    table = Table(title=f"[bold]{suite_name}[/bold]", box=box.ROUNDED)
    table.add_column("ID", style="dim")
    table.add_column("Pass", justify="center")
    table.add_column("Response (truncated)")
    table.add_column("Detail", style="dim")

    for r in results:
        status = "[green]✓[/green]" if r.scorer_result.passed else "[red]✗[/red]"
        snippet = r.response[:60].replace("\n", " ")
        if len(r.response) > 60:
            snippet += "…"
        table.add_row(r.case.id, status, snippet, r.scorer_result.detail)

    console.print(table)

    pct = 100 * passed // total if total else 0
    color = "green" if passed == total else "yellow" if passed > 0 else "red"
    console.print(f"\n[{color}]{passed}/{total} passed[/{color}]  ({pct}%)\n")
