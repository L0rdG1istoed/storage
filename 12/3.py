import csv

file = "numbers.csv"

data = [
    [100, 200, 300]
]

with open(file, mode="w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(data)

total_sum = 0
with open(file, mode="r", encoding="utf-8") as f:
    reader = csv.reader(f)
    for index, row in enumerate(reader, start=1):
        numbers = [float(num) for num in row]
        row_sum = sum(numbers)
        total_sum += row_sum
        print(f"Сумма в строке {index}: {row_sum}")

print(f"Общий итог: {total_sum}")
