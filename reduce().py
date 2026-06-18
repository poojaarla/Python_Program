from functools import reduce
nums=[1,2,3,4]
result=reduce(lambda a,b:a+b,nums,10)
print(result)

s= ['P', 'y', 't', 'h', 'o', 'n']
result=reduce(lambda a,b:a+b,s)
print(result)


from functools import reduce
nums=[10,26,25,90]
result=reduce(lambda a,b:a+b,filter(lambda x:x%5==0,map(lambda x:x*x,nums)))
print(result)


from functools import reduce
k=[1,2,3,4,5,6,7,8,9,10]
result=reduce(lambda x,y:x+y,filter(lambda x:x%3==0,map(lambda x:x*7,k)))
print(result)

from functools import reduce
k=[1,2,3,4,5,6,7,8,9,10]
result=reduce(lambda x,y:x*y,k)
print(result)