import time
import psutil
from datetime import datetime
from rich.live import Live
from rich.layout import Layout
from rich.panel import Panel
from rich.table import Table
from rich.console import Console
from rich.text import Text

console = Console()


def make_layout() -> Layout:
    layout = Layout()
    layout.split_column(
        Layout(name="header", size=3),
        Layout(name="body", ratio=1),
        Layout(name="footer", size=3),
    )
    layout["body"].split_row(
        Layout(name="metrics", ratio=2),
        Layout(name="processes", ratio=1),
    )
    return layout


def generate_header() -> Panel:
    grid = Table.grid(expand=True)
    grid.add_column(justify="left", ratio=1)
    grid.add_column(justify="right", ratio=1)
    grid.add_row(
        "[bold cyan]🛡️  SENTINEL SYSTEM MONITOR[/bold cyan] [white]v1.0[/white]",
        f"[bold white]{datetime.now().strftime('%H:%M:%S')}[/bold white]",
    )
    return Panel(grid, style="white on blue")


def get_metrics_panel() -> Panel:
    table = Table(expand=True, border_style="green", box=None)
    table.add_column("Resource", style="cyan", ratio=1)
    table.add_column("Usage", justify="right", ratio=2)

    cpu_pct = psutil.cpu_percent()
    table.add_row(
        "CPU Load",
        f"[bold {'red' if cpu_pct > 80 else 'green'}]{cpu_pct}%[/bold {'red' if cpu_pct > 80 else 'green'}]",
    )

    mem = psutil.virtual_memory()
    table.add_row(
        "Memory",
        f"{mem.used / (1024**3):.1f}GB / {mem.total / (1024**3):.1f}GB ({mem.percent}%)",
    )

    disk = psutil.disk_usage("/")
    table.add_row("Disk (/) ", f"{disk.percent}% used")
    return Panel(table, title="[bold green]System Resources[/bold green]")


def get_process_panel() -> Panel:
    table = Table(expand=True, box=None)
    table.add_column("PID", style="dim")
    table.add_column("Name")
    table.add_column("%", justify="right")
    try:
        procs = sorted(
            psutil.process_iter(["pid", "name", "memory_percent"]),
            key=lambda p: p.info["memory_percent"] or 0,
            reverse=True,
        )[:8]
        for p in procs:
            table.add_row(
                str(p.info["pid"]),
                p.info["name"][:15],
                f"{p.info['memory_percent']:.1f}",
            )
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        table.add_row("-", "Access Denied", "-")
    return Panel(table, title="[bold yellow]Top Processes (Mem)[/bold yellow]")


def run_sentinel():
    layout = make_layout()

    # FIX: Use rich.text.Text for alignment inside a Panel
    footer_text = Text(
        "Press Ctrl+C to Exit | 8th Sem CS Project",
        justify="center",
        style="bold white",
    )
    layout["footer"].update(Panel(footer_text))

    with Live(layout, refresh_per_second=4, screen=True):
        try:
            while True:
                layout["header"].update(generate_header())
                layout["metrics"].update(get_metrics_panel())
                layout["processes"].update(get_process_panel())
                time.sleep(0.2)
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    run_sentinel()
