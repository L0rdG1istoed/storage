import random
a = int(input())
b = int(input())
c = random.randint(a,b)
def f(c):
    f = int(input())
    while f != c:
        if f > c:
            print('Перелет')
        else:
            print('Недолет')
        f = int(input())
    print('Число угадано')
f(c)


  
