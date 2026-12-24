import numpy as np
def f():
    a = np.random.randint(0, 100, size=(12, 12))

    b = np.random.random((3, 3, 2))

    n = 5
    c = np.zeros((n, n), dtype=int)
    c[1:-1, 1:-1] = 1

    d = np.diag([1, 2, 3, 4], k=1)

    e = np.array([[0, 1], [1, 0]])
    e1 = np.tile(e, (4, 4))
    print(a,b,c,d,e1, sep = "\n")
f()
