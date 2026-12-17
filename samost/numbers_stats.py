import random

with open("numbers.txt", "w", encoding="utf-8") as f:
    for _ in range(10):
        f.write(str(random.randint(1, 100)) + "\n")

with open("numbers.txt", encoding="utf-8") as f:
    numbers = [int(x) for x in f]

total = sum(numbers)
average = total / len(numbers)

print("Числа:", numbers)
print("Сумма:", total)
print("Среднее:", average)

with open("result.txt", "w", encoding="utf-8") as f:
    f.write(f"Сумма: {total}\n")
    f.write(f"Среднее: {average:.2f}\n")
