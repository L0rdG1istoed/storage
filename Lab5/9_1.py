x = float(input())
eps = float(input())

def f(x, eps):
    k = 1
    d = 0.5 * (k + x / k)
    
    while abs(d - k) >= eps:
        k = d
        d = 0.5 * (k + x / k)
        
    return d

print(f(x, eps))





