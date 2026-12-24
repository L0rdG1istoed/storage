import csv

filename = 'data-861-15-12-2026.csv'

def f():
    with open(filename, mode="r", encoding="utf-8") as file:
        r = csv.reader(file, delimiter=";")
        h = next(r)
        for i in r:
            print(" | ".join(i))

def g():
    with open(filename, mode="r", encoding="utf-8") as file:
        d = csv.DictReader(file, delimiter=";")
        for r in d:
            f = ", ".join(f"{key}: {value}" for key, value in r.items())
            print(f)
f()
g()
