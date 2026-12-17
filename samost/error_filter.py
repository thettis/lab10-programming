with open("../app.log", encoding="utf-8") as f:
    with open("errors.txt", "w", encoding="utf-8") as out:
        for line in f:
            if "ERROR" in line:
                out.write(line)

print("Готово: найденные ERROR записаны в errors.txt")
