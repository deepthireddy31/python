#using __str__()
class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def __str__(self):
        return f"Name:{self.name},marks:{self.marks}"
    
s1=student("rahul",34)
s2=student("prem",45)
print(s1)
print(s2)


        