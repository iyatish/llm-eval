from __future__ import annotations

import typer
from rich.console import Console

from .report import print_results
from .runner import load_suite, run_suite

app = typer.Typer(
    help="evalbench — run structured LLM evals from YAML definitions.",
    no_args_is_help=True,
)
console = Console()


@app.command()
def run(
    suite: str = typer.Argument(..., help="Path to a YAML eval suite file"),
    tag: str | None = typer.Option(None, "--tag", "-t", help="Filter cases by tag"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Print full responses"),
) -> None:
    """Run an eval suite and print a scored results table."""
    try:
        loaded = load_suite(suite)
    except FileNotFoundError:
        console.print(f"[red]Error:[/red] File not found: {suite}")
        raise typer.Exit(1)
    except Exception as e:
        console.print(f"[red]Error loading suite:[/red] {e}")
        raise typer.Exit(1)

    if tag:
        loaded.cases = [c for c in loaded.cases if tag in c.tags]
        if not loaded.cases:
            console.print(f"[yellow]No cases matched tag '{tag}'[/yellow]")
            raise typer.Exit(0)

    console.print(
        f"Running [bold]{loaded.name}[/bold] ({len(loaded.cases)} cases) "
        f"against [cyan]{loaded.provider}/{loaded.model}[/cyan]…\n"
    )

    results = run_suite(loaded)

    if verbose:
        for r in results:
            console.rule(r.case.id)
            console.print(r.response)
            console.print()

    print_results(results, loaded.name)


@app.command()
def validate(
    suite: str = typer.Argument(..., help="Path to a YAML eval suite file"),
) -> None:
    """Validate a suite file without running it."""
    try:
        loaded = load_suite(suite)
        console.print(
            f"[green]✓[/green] Valid — [bold]{loaded.name}[/bold] "
            f"({len(loaded.cases)} cases, {loaded.provider}/{loaded.model})"
        )
    except Exception as e:
        console.print(f"[red]✗ Invalid suite:[/red] {e}")
        raise typer.Exit(1)


if __name__ == "__main__":
    app()
