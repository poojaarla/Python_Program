nums=[1,2,3,5]
result=list(map(lambda x:x*x,nums))
print(result)

nums=[[1,2],[3,4],[5,6]]
result=list(map(lambda x:[i+5 for i in x],nums))
print(result)

nums=[10,20,30]
result=list(map(lambda x:x*2,nums))
print(result)

nums=[[10,20],[30,40]]
result=list(map(lambda x:[i*2 for i in x],nums))
print(result)

nums=[1,2,3,4]
result=list(map(lambda x:x*2,nums))
print(result)

nums=[2,4,6,8,10]
result=list(map(lambda x:"even" if x%2==0 else "odd",nums))
print(result)

nums=[1,2,3,4,5]
result=list(map(lambda x:x+5,nums))
print(result)

nums=[1,2,3,4,5,6,7]
result=list(map(lambda x:x+2 if x%2==0 else x+1,nums))
print(result)

words=["apple","banana","grapes"]
result=list(map(lambda x:len(x),words))
print(result)

nums=[2,5,6,7]
result=list(map(lambda x:x*2 if x%2==0 else x+5,nums))
print(result)

data=[[1,2],[3,4],[5,6]]
result=list(map(lambda x:[i+5 for i in x],data))
print(result)

nums=[1,2,3,4,5]
result=list(map(lambda x: " square is "  +  str(x*x),nums))
print(result)

data = [("Ram", 85), ("Ravi", 95), ("Kiran", 75)]
result=list(map(lambda x:(x[0],x[1]+5),data))
print(result)

data = {
    "ram": 89,
    "ravi": 90,
    "kiran": 75
}
result=dict(map(lambda x:(x[0],x[1]+5),data.items()))
print(result)

data = {
    "ram": 89,
    "ravi": 90,
    "kiran": 75
}
result=dict(map(lambda x:(x[0],x[1]**2),data.items()))
print(result)

data = [
    {"name": "ram", "marks": 89},
    {"name": "ravi", "marks": 90}
]
result = list(map(lambda x: {"name": x["name"], "marks": x["marks"] + 5}, data))

print(result)

nums=[[2,3],[4,5],[6,7]]
result=list(map(lambda x:[i+5 for i in x],nums))
print(result)

s="pooja"
result=list(map(ord,s))
print(result)

l= [10, 350, 10, 350, 20]
result=list(map(lambda x:(x,type(x),id(x)),l))
print(result)

s="pooja"
result=list(filter(lambda x: x not in "AEIOUaeiou",s))
print(result)

result=list(map(lambda x:str(x),[1,2,3]))
print(result)

l=[1,2,3,4,6]
result=list(map(lambda x: x if x%2==0 else None,l))
print(result)