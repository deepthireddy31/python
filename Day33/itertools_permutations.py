#permutations()generates different arrangements of elements.
from itertools import permutations
numbers=["23","7","4","39","4","8"]
result=permutations(numbers,2)
for item in result:
    print(item)
