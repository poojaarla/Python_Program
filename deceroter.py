def dec(func):
    def inner(n):
        print("Starting this function")
        func(n)
        print("Ending this function")
    return inner

def greet(name):
    print("Hello " + name)
greet=dec(greet)
greet("Pooja")


def dec(func):
    def inner(n):
        func(n)
        print("How are you?")
        print("What are you doing?")
    return inner
@dec
def greet(name):
    print("Hello " + name)
greet("Pooja")

def login(func):
    def inner():
        print("checking login")
        func()
    return inner
@login
def dashboard():
    print("dashboard opened")
dashboard()

