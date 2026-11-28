#combinations() selects elements without considering their order.
from itertools import combinations
students=["A","B","C","D","E"]
result=combinations(students,3)
for item in result:
    print(item)