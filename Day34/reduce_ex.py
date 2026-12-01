#reduce() in functools
from functools import reduce
numbers=[2,3,4,5,6]
result=reduce(lambda a,b:a*b,numbers)
print(result)

#example
numbers=[45,12,89,34,67]
output=reduce(lambda x,y:x if x > y else y,numbers)
print(output)
#example:
words=["python","is","interseting"]
result=reduce(lambda a, b:a +" "+b,words)
print(result)
