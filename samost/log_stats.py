counts = {"ERROR": 0, "WARNING": 0, "INFO": 0}

with open("../app.log", encoding="utf-8") as f:
    for line in f:
        if "ERROR" in line:
            counts["ERROR"] += 1
        elif "WARNING" in line:
            counts["WARNING"] += 1
        elif "INFO" in line:
            counts["INFO"] += 1

print(counts)
with open("report.txt", "w", encoding="utf-8") as f:
    f.write(f"ERROR: {counts['ERROR']}\n")
    f.write(f"WARNING: {counts['WARNING']}\n")
    f.write(f"INFO: {counts['INFO']}\n")
