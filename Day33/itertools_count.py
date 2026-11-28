#itertools module provides tools for working efficiently with iterators
#  and creating combinations, permutations, and repeated sequences.
#Write a program using itertools.count() that starts with 5 , gap 5 and ends at 30:
from itertools import count
for num in count(5,5): #starting gap blw numbers
    print(num)
    if num>=30:
        break

