import re

t = "У меня 1 яблоко, 12 груш и 1 апельсин."
def f(t):
    r = re.sub(r'\b1\b', 'один', t)
    print(r)
f(t)
