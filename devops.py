"""Комплексная задача (DevOps-скрипт): анализ системных логов и отчёт."""

import os
import re
import sys
from collections import Counter

LOG_PATTERN = re.compile(
    r"(?P<date>\d{4}-\d{2}-\d{2})\s+"
    r"(?P<time>\d{2}:\d{2}:\d{2})\s+"
    r"\[(?P<level>[A-Z]+)\]\s+"
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\s+-\s+"
    r"(?P<message>.+)"
)


def parse_log_line(line: str) -> dict | None:
    """Разбирает строку лога; возвращает словарь или None для некорректной строки."""
    match = LOG_PATTERN.search(line)
    if match:
        return match.groupdict()
    return None


def analyze(lines: list) -> tuple:
    """Считает статистику: уровни, уникальные IP, ошибки по IP, пропуски."""
    levels = Counter()
    unique_ips = set()
    error_ips = Counter()
    skipped = 0
    for line in lines:
        data = parse_log_line(line.strip())
        if not data:
            if line.strip():
                skipped += 1
            continue
        levels[data["level"]] += 1
        unique_ips.add(data["ip"])
        if data["level"] == "ERROR":
            error_ips[data["ip"]] += 1
    return levels, unique_ips, error_ips, skipped


def ip_key(ip: str) -> tuple:
    """Ключ для сортировки IP-адресов по числовым октетам."""
    return tuple(int(part) for part in ip.split("."))


def build_report(levels: Counter, unique_ips: set, error_ips: Counter, skipped: int) -> str:
    """Формирует текст отчёта."""
    total = sum(levels.values())
    lines = [
        "ОТЧЁТ ПО АНАЛИЗУ ЛОГОВ",
        "=" * 30,
        f"Всего записей: {total}",
        f"Пропущено некорректных строк: {skipped}",
        "",
        "Записи по уровням:",
    ]
    for level, count in sorted(levels.items()):
        lines.append(f"  {level}: {count}")
    lines.append("")
    lines.append(f"Уникальные IP-адреса ({len(unique_ips)}):")
    for ip in sorted(unique_ips, key=ip_key):
        lines.append(f"  {ip}")
    lines.append("")
    if error_ips:
        worst_ip, worst_count = error_ips.most_common(1)[0]
        lines.append(
            f"Самый проблемный IP: {worst_ip} (ошибок ERROR: {worst_count})"
        )
    else:
        lines.append("Ошибок ERROR не найдено")
    return "\n".join(lines)


def main() -> None:
    """Читает лог, анализирует его и сохраняет отчёт в report.txt."""
    base = os.path.dirname(os.path.abspath(__file__))
    log_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(base, "app.log")
    report_path = (
        sys.argv[2] if len(sys.argv) > 2 else os.path.join(base, "report.txt")
    )

    try:
        with open(log_path, encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f"Ошибка: файл логов не найден: {log_path}")
        return
    except PermissionError:
        print(f"Ошибка: нет прав на чтение файла: {log_path}")
        return

    levels, unique_ips, error_ips, skipped = analyze(lines)
    report = build_report(levels, unique_ips, error_ips, skipped)

    try:
        with open(report_path, "w", encoding="utf-8") as file:
            file.write(report + "\n")
    except PermissionError:
        print(f"Ошибка: нет прав на запись файла: {report_path}")
        return

    print(report)
    print(f"\nОтчёт сохранён в файл: {report_path}")


if __name__ == "__main__":
    main()
