data = {
    "ram": 89,
    "ravi": 90,
    "kiran": 75
}
result=dict(filter(lambda x:x[1]>80,data.items()))
print(result)


data={
    "apple":90,
    "banana":100,
    "grapes":80
}
result=dict(filter(lambda x:x[1]>80,data.items()))
print(result)


s="pooja"
result=list(filter(lambda x: x not in "AEIOUaeiou",s))
print(result)


l=[10,25,33,65]
result=list(map(lambda x:x*x,l))
print(result)
result=list(filter(lambda x: x%5==0,l))
print(result)


l=[10,20,24,23,22]
result=list(filter(lambda x: x>11,l))
print(result)


nums = [12, 15, 7, 18, 20, 21, 25]
result=list(filter(lambda x:(x%3==0)^(x%5==0),nums))
print(result)


c=[23,22,26,10,15,20]
result=list(map(lambda x:int((x*9/5)+32),c))
print(result)
k=list(filter(lambda x:x>60 and x<120,result))
print(k)
m=sorted(k,key=lambda x:x%4)
print(m)


d=[1,2,3,4,5,6]
result=list(filter(lambda x:x>4,d))
print(result)