import re

t = "Цвета фона: #FFFFFF, #1a2b3c, ошибочные: #12345, #GGGGGG, #1234567"
def f(t):
    c = re.findall(r'#[0-9a-fA-F]{6}\b', t)
    print(c)
f(t)
