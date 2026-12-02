from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm
from rich.table import Table
from rich.text import Text
from function import ask_panel, menu_kasir, print_data_struk, check_json
import json

check_json()
console = Console()

with open("data.json", "r") as f:
    data_kasir = json.load(f)

total = 0
total_customer = data_kasir["total_customer"]
total_barang = 0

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
            menu = menu_kasir(total)
            total = menu[0]
            total_barang += 1
            customer = "customer" + str(total_customer)
            barang = "barang" + str(total_barang)

            if customer not in data_kasir["data_customer"]:
                data_kasir["data_customer"][customer] = {
                    barang: {
                        "nama": menu[1]["nama"],
                        "jumlah": menu[1]["jumlah"],
                        "harga": menu[1]["harga"]
                    }
                }
            else:
                data_kasir["data_customer"][customer][barang] = {
                    "nama": menu[1]["nama"],
                    "jumlah": menu[1]["jumlah"],
                    "harga": menu[1]["harga"]
                }

            history = json.dumps(data_kasir, indent=4)
            with open("data.json", "w") as f:
                f.write(history)

            if not Confirm.ask("Masih ada barang lain?"):
                total_customer += 1
                data_kasir["total_customer"] = total_customer
                data_kasir["data_customer"][customer].update({"total": total})
                append_total = json.dumps(data_kasir, indent=4)
                with open("data.json", "w") as f:
                    f.write(append_total)

                console.print(
                    Panel(
                        Text.from_markup(f"Terima Kasih Telah Berbelanja!"),
                        border_style="green",
                        padding=(1, 3),
                        width=40
                    )
                )

                console.print(
                    Panel(
                        Text.from_markup(f"{print_data_struk(data_kasir["data_customer"][customer])}"),
                        border_style="green",
                        padding=(1, 1),
                        width=40
                    )
                )

                console.print(
                    Panel(
                        Text.from_markup(f"Total Belanja: [bold green]{data_kasir["data_customer"][customer]['total']}[/bold green]"),
                        border_style="green",
                        padding=(1, 3),
                        width=40
                    )
                )

                input("\nTekan Enter untuk kembali ke menu utama...")
                total = 0
                total_barang = 0
                break
    elif menu == 2:
        while True:
            console.clear()
            
            tabel = Table(box=box.ROUNDED, title="Laporan Transaksi")
            tabel.add_column("No", style="cyan")
            tabel.add_column("Customer")
            tabel.add_column("Nama Barang")
            tabel.add_column("Jumlah")
            tabel.add_column("Harga")

            no = 0
            total_keseluruhan = 0

            for item in data_kasir["data_customer"]:
                if item.startswith('customer'):
                    for barang in data_kasir["data_customer"][item]:
                        no += 1
                        if barang != "total":
                            tabel.add_row(
                                str(no),
                                f"Customer {str(list(data_kasir["data_customer"].keys()).index(item) + 1)}",
                                data_kasir["data_customer"][item][barang]['nama'],
                                str(data_kasir["data_customer"][item][barang]['jumlah']),
                                str(data_kasir["data_customer"][item][barang]['harga'])
                        )
                total_keseluruhan += data_kasir["data_customer"][item]["total"]

            console.print(tabel)
            console.print(
                Panel(
                    Text.from_markup(f"Total Omzet Hari Ini: [bold green]{total_keseluruhan}[/bold green]"),
                    border_style="green",
                    padding=(1, 1),
                    width=40
                )
            )

            input("\nTekan Enter untuk kembali ke menu utama...")
            break
    else:
        console.print("\n[red]Menu tidak valid! Silahkan pilih menu yang tersedia.[/red]")
        input("\nTekan Enter untuk kembali ke menu utama...")