import numpy as np
def f():
    a = np.zeros(10)
    a[5] = 1
    b = np.arange(15)
    c = np.linspace(3, 10, 12)
    d = np.full(8, 3.2)
    e = np.random.randint(12, 44, size=10)
    print(a,b,c,d,e, sep = "\n")
f()
