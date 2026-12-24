import numpy as np
import random

a = 1
b = 9
n = 10

def f(a,b,n):
    ar = np.random.randint(a, b + 1, size=n)
    print(ar)

    k = ar[(ar > 4) & (ar % 3 == 0)]
    print(k)

    ar2 = ar.copy()
    p = (ar2 >= 4) & (ar2 <= 7)
    ar2[p] = -ar2[p]
    print(ar2)

    ar3 = np.random.randint(a, b + 1, size=n)
    print(ar3)
    k1 = np.sum(ar == ar3)
    print(k1)
f(a,b,n)
