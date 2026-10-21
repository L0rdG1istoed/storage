a = int(input())
b = int(input())
def f(a, b):
    if a == b:
        return a
    elif a > b:
        return f(a - b, b)
    else:
        return f(a, b - a)

print(f(a, b))


