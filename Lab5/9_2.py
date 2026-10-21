x = float(input())
eps = float(input())
k = 1
def f(x, eps, k):
    d = 0.5 * (k + x / k)
    
    if abs(d - k) < eps:
        return d
    
    return f(x, eps, d)

print(f(x, eps, k))






