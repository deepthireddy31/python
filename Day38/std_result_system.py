#Student Result System
class student():
    def __init__(self,name,rollno,marks):
        self.name=name
        self.rollno=rollno
        self.marks=marks

    def __str__(self):
        return f"name:{self.name},rollno:{self.rollno},marks:{self.marks}"

    def __repr__(self):
        return f"student('{self.name}',{self.rollno},{self.marks})" 

    def __len__(self):
        return len(self.marks)  
    def __eq__(self, other):
        return self.rollno==other.rollno
    def __add__(self,other_marks):
        return sum(self.marks)+sum(other_marks.marks)
         
s1=student("sanju",4,[56,67,88])
s2=student("praveen",2,[67,69,34])
s3=student("dhanu",4,[96,23,67,43]) 
print(s1)
print(s2)
print(repr(s1))
print(repr(s2))  
print(len(s3))
#equals
print(s1==s2)
print(s3==s1) 
#add
print(s1+s2)
print(s1+s3)
        