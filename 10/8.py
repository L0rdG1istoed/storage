import numpy as np
import random

a = int(input())
b = int(input())
N = int(input())
M = int(input())

arr1 = np.random.randint(a, b + 1, size=(N, M))
arr2 = np.random.randint(a, b + 1, size=(M, N))

print(arr1)
print(arr2)

def f(a,b):
    p = a @ b
    print(p)

    if N == M:
        print(np.diag(p))
    else:
        print("Не квадратные они але")
f(arr1,arr2)

