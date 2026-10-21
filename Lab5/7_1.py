a = int(input())
b = int(input())
def f(a,b):
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    print(a)
f(a,b)

