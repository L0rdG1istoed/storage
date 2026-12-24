def f():
    lst = {}  # cpisok
    while True:
        pn = input().strip()  # pynkt v spiske
        if not pn:
            break

        n, i, c, p = pn.split()  # imya, vesh, kolichestvo, zena
        c = int(c)
        p = int(p)
        if n not in lst:
            lst[n] = {'items': {}, 'total': 0}
        lst[n]['items'][i] = lst[n]['items'].get(i, 0) + c
        lst[n]['total'] += c * p
    for n in lst:
        print(n + ':')
        for i in lst[n]['items']:
            print(i, lst[n]['items'][i])
        print('Rashodi:', lst[n]['total'])


f()
