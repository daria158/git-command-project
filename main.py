#!/usr/bin/env python3
"""
Главный модуль приложения
"""
import utils
import config

def main():
    print("Запуск приложения...")
    print(f"Режим: {config.MODE}")
    print(f"Версия: {config.VERSION}")
    utils.show_help()

if __name__ == "__main__":
    main()
