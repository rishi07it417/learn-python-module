
def add(a,b):
    print('__name__ in calc Module',__name__)
    return a+b
    return a+b

def sub(a,b):
    print('__name__ in calc Module',__name__)
    return a-b

def mul(a,b):
    print('__name__ in calc Module',__name__)
    return a*b

def div(a,b):
    print('__name__ in calc Module',__name__)
    return a/b

def main():
    a = 10
    b = 5

    print(f'{a} + {b} = {add(a,b)}')
    print(f'{a} - {b} = {sub(a,b)}')
    print(f'{a} * {b} = {mul(a,b)}')
    print(f'{a} / {b} = {div(a,b)}')

if __name__ == '__main__':
    main()