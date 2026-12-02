from rich.console import Console
from rich.panel import Panel
import os
import json

console = Console()

def check_json():
    config_json = {
        "total_customer": 1,
        "data_customer": {}
    }
    if not os.path.exists("data.json"):
        with open("data.json", "w") as f:
            json.dump(config_json, f)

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
    data = {}
    nama = ask_panel("Masukkan nama barang", str)
    jumlah = ask_panel("Masukkan jumlah barang", int)
    harga = ask_panel("Masukkan harga satuan barang", int)

    total_sekarang = count_total(nama, jumlah, harga, total)
    total += total_sekarang

    data["nama"] = nama
    data["jumlah"] = jumlah
    data["harga"] = harga

    return (total, data)

def print_data_struk(data_struk: dict):
    data = ""
    for item in data_struk:
        if item != "total":
            data += f"{data_struk[item]['nama']} {data_struk[item]['jumlah']} {data_struk[item]['harga']}\n"

    return data
