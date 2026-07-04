def valid(func):
    def inner(x,y):
        if isinstance(x,int) and isinstance(y,int):
            print(f"multiplying {x} and {y}")
            func(x,y)
        else:
            return " Integers values only"
    return inner
@valid
def multiply(x,y):
    print(x*y)