#revision of day 33
#count:
from itertools import count
for  num in count(2,3):
    print(num)
    if num>=20:
        break 
#product:
from itertools import product
colors=["red","blue"]
sizes=["S","M","L"]
output=product(colors,sizes)
for item in output:
    print(item)
#permutataions:
from itertools import permutations
items=["A","B","C"]
for item in permutations(items,2):
    print(item)
#combinations:
from itertools import combinations
items=["A","B","C"]
print("combinations")
for item in combinations(items,2):
    print(item)