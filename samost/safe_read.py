def safe_read(filename):
    try:
        with open(filename, encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        print("Файл не найден:", filename)
        return []
    except PermissionError:
        print("Нет прав на чтение:", filename)
        return []


print(safe_read("../app.log"))
print(safe_read("no_file.txt"))
