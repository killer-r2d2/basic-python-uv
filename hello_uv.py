from rich import print
from rich.panel import Panel
from rich.table import Table

def main():
    # Einfache farbige Ausgabe
    print("[bold green]Hallo aus deiner uv + Python Umgebung![/bold green] :snake:")

    # Panel anzeigen
    panel_text = (
        "[bold white]Du benutzt gerade:[/bold white]\n"
        "- [cyan]uv[/cyan] für das Environment und Paketmanagement\n"
        "- [cyan]rich[/cyan] für hübsche Terminal-Ausgaben"
    )
    print(Panel(panel_text, title="uv + Python Setup", border_style="magenta"))

    # Kleine Tabelle anzeigen
    table = Table(title="Mini Übersicht")

    table.add_column("Schritt", style="bold cyan")
    table.add_column("Befehl", style="bold yellow")

    table.add_row("1", "uv venv")
    table.add_row("2", "source .venv/bin/activate")
    table.add_row("3", "uv pip install rich")
    table.add_row("4", "python hello_uv.py")

    print(table)

if __name__ == "__main__":
    main()
