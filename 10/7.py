import numpy as np
import random

a = float(input())
b = float(input())
n = int(input())
k = int(input())
arr = np.random.uniform(a, b, size=n)

def f(arr, k):
    return np.sort(arr)[::-1][:k]


print(np.round(arr, 2))
print(np.round(f(arr, k), 2))
