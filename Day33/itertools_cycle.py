#itertools cycle example
from itertools import cycle
days=["Thus","Fri","Sat","Sun"] 
count=0
for day in cycle(days):
    print(day)
    count+=1
    if count==11:
        break