import re

t = "Аист и утка увидели Озеро. Я пошел в лес."
def f(t):
    v = "аеёиоуыэюяaeiouy"
    p = rf'\b[{v}][а-яёa-z]*\b'

    w = re.findall(p, t, flags=re.IGNORECASE)
    print(w)
f(t)
