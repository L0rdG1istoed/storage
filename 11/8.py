def f8(file1, file2):
    with open(file1, 'r', encoding='utf-8') as f1, \
         open(file2, 'r', encoding='utf-8') as f2:

        for line_num, (line1, line2) in enumerate(zip(f1, f2), start=1):
            if line1.rstrip('\r\n') != line2.rstrip('\r\n'):
                return line_num
    return 0



with open('file_a.txt', 'w', encoding='utf-8') as f:
    f.write("Первая строка\nВторая строка\nТретья строка\n")

with open('file_b.txt', 'w', encoding='utf-8') as f:
    f.write("Первая строка\nВторая строкА\nТретья строка\n")

diff_line = f8('file_a.txt', 'file_b.txt')
print(f"Номеp строки: {diff_line}")
