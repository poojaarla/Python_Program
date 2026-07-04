def login(func):
    def inner():
        un=input("enter username:")
        pw=input("enter password:")
        if un=="pooja" and pw==" dharma":
            return func()
        else:
            return "invalid credentials"
    return inner
@login
def securefile():
    return "securefile"
print(securefile())



#login using profile in global

profile= {
    "un":"pooja",
    "pw":"dharma"


}
def login(func):
    def inner():
        un=input("enter username:")
        pw=input("enter password:")
        if un==profile["un"] and pw==profile["pw"]:
            return func()
        else:
            return "invalid credentials"
    return inner
@login
def securefile():
    return "securefile"
print(securefile())