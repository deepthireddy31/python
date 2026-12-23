#Task 3 – Inheritance
#parent class
class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class student(person):
    def __init__(self, name, age,rollno,branch):
        super().__init__(name, age)
        self.rollno=rollno
        self.branch=branch
    def display_person(self):
        print("Name:",self.name)
        print("age:",self.age)
        print("rollno:",self.rollno)
        print("branch:",self.branch)

s1=student("poorva",23,2,"cse")
s2=student("pavan",19,4,"ds")
s1.display_person()
s2.display_person()

