import csv

with open("grades.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    totals = {}
    counts = {}
    for row in reader:
        name = row["ФИО"]
        grade = int(row["Оценка"])
        totals[name] = totals.get(name, 0) + grade
        counts[name] = counts.get(name, 0) + 1

for name in totals:
    print(name, ":", round(totals[name] / counts[name], 2))
