import typer
from rich import box
from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm, Prompt
from rich.table import Table
from rich.text import Text
from function import ask_panel, menu_kasir

console = Console()
history_belanja = []

# add dictionary buat history belanja

total = 0
while True:
    console.clear()
    console.print(
        Panel(
            Text.from_markup("[bold cyan]CLI KASIR[/bold cyan]\n[dim]Sistem Kasir Permudah Pendataan Transaksi[/dim]", justify="center"),
            border_style="cyan",
            padding=(1, 3),
            expand=True
        )
    )

    menu = ask_panel("Silahkan pilih menu:\n\n1. Menu Kasir\n2. Menu Laporan\n3. Keluar", int)

    if menu == 3:
        console.print("\n[green]Sampai Jumpa Lagi![/green]")
        break
    elif menu == 1:
        while True:
            total = menu_kasir(total)
            if not Confirm.ask("Masih ada barang lain?"):
                console.print("\n[green]Terimakasih![/green]")
                break

# tabel = Table(box=box.ROUNDED, title="Hasil")
# tabel.add_column("No", style="cyan")
# tabel.add_column("Item")
# tabel.add_row("1", "Satu")
# tabel.add_row("2", "Dua")
# console.print(tabel)

# if Confirm.ask("Lanjut?"):
#     console.print("[green]Selesai![/green]")