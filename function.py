from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm

console = Console()

def count_total(nama: str, jumlah: int, harga: int, total: int) -> int:
    total = jumlah * harga
    return total

def ask_panel(question: str, data_type: type) -> str:
    try:
        console.print(Panel(question, border_style="cyan", width=40, padding=(1, 3)))
        return data_type(input("> "))
    except ValueError:
        console.print("[red]Input tidak valid![/red]")
        return ask_panel(question, data_type)

def menu_kasir(total: int) -> int:
    nama = ask_panel("Masukkan nama barang", str)
    jumlah = ask_panel("Masukkan jumlah barang", int)
    harga = ask_panel("Masukkan harga barang", int)

    total_sekarang = count_total(nama, jumlah, harga, total)
    total += total_sekarang

    console.print(
        Panel(f"Total harga: [bold green]{total}[/bold green]", title="Hasil", border_style="green", width=40)
    )

    return total