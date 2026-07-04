def dec(func):
    def inner(n):
        print("Function is Starting")
        func(n)
        print("Function is Ending")
    return inner
@dec
def greet(name):
    print("Hello " + name)
greet("Pooja")


def dec(func):
    def inner(*args, **kwargs):

        result= func(*args, **kwargs)

        return result
    return inner
@dec
def add(a, b):
    print(a+b)
add(50,89)
add(100,600)
