tasks = ["[ ] Купить хлеб", "[ ] Сделать лабораторную"]

with open("tasks.txt", "w", encoding="utf-8") as f:
    for task in tasks:
        f.write(task + "\n")

tasks.append("[ ] Позвонить маме")
tasks[0] = "[X] Купить хлеб"

with open("tasks.txt", "w", encoding="utf-8") as f:
    for task in tasks:
        f.write(task + "\n")

with open("tasks.txt", encoding="utf-8") as f:
    print(f.read())
