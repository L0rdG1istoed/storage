def f1(a, b):
    with open(a, 'r', encoding='utf-8') as infile, \
         open(b, 'w', encoding='utf-8') as outfile:
        for line in infile:
            n = [int(x) for x in line.split()]
            outfile.write(f"{sum(n)}\n")

with open('n.txt', 'w', encoding='utf-8') as f:
    f.write("10 20 30\n5\n 100 200 \n")

f1('n.txt', 's.txt')

with open('s.txt', 'r', encoding='utf-8') as f:
    print(f.read())
