#lru_cache()in functool:
from functools import lru_cache
@lru_cache(maxsize=None)
def square(n):
    print("calaculating....")
    return n*n

print(square(4))
print(square(4))
print(square(4))

