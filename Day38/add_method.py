#using __add__()
class marks():
    def __init__(self,marks):
        self.marks=marks
    def __add__(self,other):
        return self.marks+other.marks
m1=marks(80)
m2=marks(90)
m3=marks(45)
print(m1+m2)
print(m2+m3)
