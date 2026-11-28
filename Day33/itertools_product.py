#product() generates all possible combinations between two or more iterables
# product() generates the Cartesian product — every possible pair.
#product itertool example:

from itertools import product
courses=["python","sql","ml","c"]
levels=["beginner","advanced"]
result=product(courses,levels)
for item in result:
    print(item)