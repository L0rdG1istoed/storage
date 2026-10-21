z = int(input())

def f(z):
    s = 0
    b = z
    while b > 0:
        s += b
        b -= 1
    for i in range(z-1):
        a = int(input())
        s -= a
    print(s)

f(z)
