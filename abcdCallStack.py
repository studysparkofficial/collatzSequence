def a():
    print('a() starts')
    b()
    d()
    print('a() returns')

def b():
    print('b() starts')
    c()
    print('b() returns')

def c():
    print('c() starts')
    print('c() returns')

def d():
    print('d() starts')
    print('d() returns')

a()
#a starts b starts c starts c returns b returns d starts d returns a returns
#a() starts b() starts c() starts c() returns b() returns d() starts d() returns a() returns