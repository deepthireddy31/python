#partial() in functools
from functools import partial
def calculate_discount(price,discount):
    return price-discount
amount=partial(calculate_discount,10)
print(amount(1000))
#print(amount)
