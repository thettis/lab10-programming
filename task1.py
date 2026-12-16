"""Задание 1: чтение файла и вывод строк, содержащих ERROR."""

import os
import sys


def filter_errors(path: str) -> list:
    """Возвращает строки файла, содержащие слово ERROR."""
    result = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            if "ERROR" in line:
                result.append(line.rstrip("\n"))
    return result


def main() -> None:
    """Читает файл и печатает строки с ERROR."""
    default_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "app.log"
    )
    path = sys.argv[1] if len(sys.argv) > 1 else default_path

    try:
        lines = filter_errors(path)
    except FileNotFoundError:
        print(f"Ошибка: файл {path} не найден")
        return

    print(f"Файл: {path}")
    print(f"Найдено строк с ERROR: {len(lines)}")
    print("-" * 60)
    for line in lines:
        print(line)


if __name__ == "__main__":
    main()
