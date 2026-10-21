n = int(input())

def f1(n):
    r = 1
    for i in range(1, n + 1):
        r *= i
    return r


def f2(n):
    r = 1
    i = 1
    while i <= n:
        r *= i
        i += 1
    return r


def f3(n):
    if n == 0 or n == 1:
        return 1
    return n * f3(n - 1)




print(f1(n))
print(f2(n))
print(f3(n))




