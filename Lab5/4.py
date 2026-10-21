a = int(input())
b = int(input())

def f(a,b):
    if a < b:
        s = a
        e = b
    else:
        s = b
        e = a
    n = int(input())
    while not(n < e and n > s):
        print("Введите число")
        n = int(input())
        
        
    print("Число корректное")
            
f(a,b)

  
