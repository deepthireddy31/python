#using __repr__()
class product():
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def __repr__(self):
        return f"product('{self.name}',{self.price})"
p1=product("rajesh",67)
p2=product("manoj",58)
print(repr(p1))
print(repr(p2))