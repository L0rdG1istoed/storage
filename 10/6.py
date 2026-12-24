import numpy as np
import random

a = float(input())
b = float(input())
n = int(input())
num = float(input())
arr = np.random.uniform(a, b, size=n)

def f(arr, num):
    idx = np.abs(arr - num).argmin()
    return arr[idx]


print(np.round(arr, 2))
print(round(f(arr, num), 2))
