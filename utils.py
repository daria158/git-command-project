#!/usr/bin/env python3
"""
Вспомогательные функции с rich
"""
from rich.console import Console
from rich.table import Table

console = Console()

def show_help():
    table = Table(title="Доступные команды")
    table.add_column("Команда", style="cyan")
    table.add_column("Описание", style="green")
    table.add_row("help", "показать справку")
    table.add_row("exit", "выход")
    table.add_row("sum", "сложить два числа")
    console.print(table)

def calculate_sum(a, b):
    result = a + b
    console.print(f"[bold green]{a} + {b} = {result}[/]")
    return result
