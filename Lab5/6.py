def f():
    n = int(input())
    t = int(input())
    m = t
    k = 1
    for i in range(n-1):
        t = int(input())
        if m > t:
            k = 1
            m = t
        elif m == t:
            k += 1
    print(k)
f()
  
