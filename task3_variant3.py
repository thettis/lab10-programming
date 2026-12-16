"""Задание 3 (вариант 3): список покупок — общая стоимость и позиции дороже 1000."""

import csv
import os

THRESHOLD = 1000


def load_purchases(path: str) -> list:
    """Читает CSV с покупками: Товар, Цена, Количество."""
    purchases = []
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            purchases.append(
                (row["Товар"], float(row["Цена"]), int(row["Количество"]))
            )
    return purchases


def total_cost(purchases: list) -> float:
    """Возвращает общую стоимость всех покупок."""
    return sum(price * quantity for _, price, quantity in purchases)


def expensive_purchases(purchases: list, threshold: float = THRESHOLD) -> list:
    """Возвращает покупки, стоимость которых больше threshold."""
    return [
        (name, price, quantity)
        for name, price, quantity in purchases
        if price * quantity > threshold
    ]


def main() -> None:
    """Выводит покупки, общую стоимость и позиции дороже 1000 руб."""
    path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "purchases.csv"
    )
    try:
        purchases = load_purchases(path)
    except FileNotFoundError:
        print(f"Ошибка: файл {path} не найден")
        return
    except (KeyError, ValueError) as e:
        print("Ошибка формата файла:", e)
        return

    print("Покупки:")
    for name, price, quantity in purchases:
        print(f"  {name:<15} {price:>8.2f} x {quantity} = {price * quantity:>10.2f}")

    print(f"\nОбщая стоимость: {total_cost(purchases):.2f} руб.")
    print(f"\nПокупки дороже {THRESHOLD} руб.:")
    for name, price, quantity in expensive_purchases(purchases):
        print(f"  {name:<15} {price * quantity:>10.2f} руб.")


if __name__ == "__main__":
    main()
