n = int(input())
def f(n):
    k = 64
    
    while k >= 1:
        c = n // k
        
        if c > 0:
            print(k, "—", c)
            
        n %= k
        k //= 2

f(n)
