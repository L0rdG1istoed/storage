import numpy as np
import random

a = 1
b = 6
n = 9
def f(a,b,n):
    ar = np.random.randint(a, b + 1, size=n)

    print(ar.max(),ar.min())

    ar[ar.argmax()] = -1
    print(ar)

    ar1 = np.sort(ar)[::-1]
    print(ar1)
f(a,b,n)
