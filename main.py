#!/usr/bin/env python3
"""
Главный модуль приложения с красивым выводом
"""
import utils
import config
from rich.console import Console
from rich.panel import Panel

console = Console()

def main():
    console.print(Panel.fit(" Запуск приложения ", style="bold green"))
    console.print(f"Режим: [bold cyan]{config.MODE}[/]")
    console.print(f"Версия: [bold yellow]{config.VERSION}[/]")
    utils.show_help()

if name == "__main__":
    main()
