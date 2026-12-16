"""Задание 2: статистика по файлу с числами (сумма, среднее, максимум)."""

import os
import sys


def read_numbers(path: str) -> list:
    """Читает числа из файла, пропуская пустые и некорректные строки."""
    numbers = []
    with open(path, encoding="utf-8") as file:
        for line_no, line in enumerate(file, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                numbers.append(float(line))
            except ValueError:
                print(f"Предупреждение: строка {line_no} пропущена ({line!r})")
    return numbers


def main() -> None:
    """Выводит сумму, среднее и максимум чисел из файла."""
    default_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "numbers.txt"
    )
    path = sys.argv[1] if len(sys.argv) > 1 else default_path

    try:
        numbers = read_numbers(path)
    except FileNotFoundError:
        print(f"Ошибка: файл {path} не найден")
        return

    if not numbers:
        print("В файле нет корректных чисел")
        return

    total = sum(numbers)
    average = total / len(numbers)
    maximum = max(numbers)

    print(f"Файл: {path}")
    print(f"Количество чисел: {len(numbers)}")
    print(f"Сумма: {total:.2f}")
    print(f"Среднее: {average:.2f}")
    print(f"Максимум: {maximum:.2f}")


if __name__ == "__main__":
    main()
