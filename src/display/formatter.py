import pandas as pd
from rich.console import Console
from rich.table import Table
from rich import box

console = Console(width=100)


class Formatter:

    def print_title(self, text: str) -> None:
        console.print(f"\n[bold cyan]{'=' * 60}[/bold cyan]")
        console.print(f"[bold white]{text.center(60)}[/bold white]")
        console.print(f"[bold cyan]{'=' * 60}[/bold cyan]\n")

    def print_top_winners(self, df: pd.DataFrame) -> None:
        self.print_title("TOP 10 DRIVERS ALL-TIME BY WINS")
        table = Table(box=box.ROUNDED, show_header=True, header_style="bold magenta")
        table.add_column("Pos", style="cyan", width=6)
        table.add_column("Driver", style="white", width=25)
        table.add_column("Wins", style="green", width=10)

        for i, row in df.iterrows():
            table.add_row(str(i + 1), row["driver"], str(row["wins"]))

        console.print(table)

    def print_driver_stats(self, stats: dict) -> None:
        name = stats.get("driver", "Unknown")
        year = stats.get("year", "")
        self.print_title(f"{name.upper()} — SEASON {year}")
        console.print(f"  [yellow]Races:[/yellow]        {stats.get('races', 0)}")
        console.print(f"  [yellow]Wins:[/yellow]         {stats.get('wins', 0)}")
        console.print(f"  [yellow]Win rate:[/yellow]     {stats.get('win_rate', 0)}%")
        console.print(f"  [yellow]Points:[/yellow]       {stats.get('total_points', 0)}")
        console.print(f"  [yellow]Pts/race:[/yellow]     {stats.get('ppr', 0)}")
        console.print(f"  [yellow]Avg pos:[/yellow]      {stats.get('mean', 0)}")
        console.print(f"  [yellow]Std dev:[/yellow]      {stats.get('std', 0)}")
        console.print(f"  [yellow]Best:[/yellow]         {stats.get('best', 0)}")

    def print_team_evolution(self, df: pd.DataFrame, name: str) -> None:
        self.print_title(f"{name.upper()} — SEASON EVOLUTION")
        table = Table(box=box.ROUNDED, show_header=True, header_style="bold magenta")
        table.add_column("Year", style="cyan", width=8)
        table.add_column("Total points", style="green", width=15)
        table.add_column("Moving avg", style="yellow", width=15)

        for _, row in df.iterrows():
            table.add_row(
                str(int(row["year"])),
                str(round(row["total_points"], 1)),
                str(row["moving_avg"]),
            )

        console.print(table)
