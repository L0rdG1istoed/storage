import csv
import json

csv1 = "data-861-15-12-2026.csv"
json_file = "data.json"
csv2 = "new_data.csv"

# 1. Из CSV в JSON
with open(csv1, mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f, delimiter=";")
    rows = list(reader)

with open(json_file, mode="w", encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False, indent=4)

print("Данные записаны в JSON.")

# 2. Из JSON обратно в CSV
with open(json_file, mode="r", encoding="utf-8") as f:
    loaded_data = json.load(f)

if loaded_data:
    fieldnames = loaded_data[0].keys()
    with open(csv2, mode="w", encoding="cp1251", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=";")
        writer.writeheader()
        writer.writerows(loaded_data)

print("Готово")
