def f():
    cr = {}
    n = []
    while True:
        ln = input().strip()
        if not ln:
            break
        if ':' in ln:
            r, c = ln.split(':', 1)
            r = r.strip()
            cs = [i.strip() for i in c.split(',')]
            for i in cs:
                cr[i] = r
        else:
            n.append(ln)
    for i in n:
        print(cr.get(i, 0))


f()
