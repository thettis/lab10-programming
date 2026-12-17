with open("notes.txt", "a", encoding="utf-8") as f:
    text = input("Введите запись: ")
    f.write(text + "\n")

with open("notes.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
