import numpy as np
import random

a = 1
b = 7
N = 5
M = 4

def f(a,b,N,M):
    ar = np.random.randint(a, b + 1, size=(N, M))
    print(ar)
    ar1 = ar - ar.mean(axis=1, keepdims=True)
    print(ar1)

    i = 1
    j = 3
    ar[[i, j]] = ar[[j, i]]
    print(ar)

    ar3 = ar.reshape(M, N)
    print(ar3)

    ar4 = ar.ravel()
    print(ar4)
f(a,b,N,M)
