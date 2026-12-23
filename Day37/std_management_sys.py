#mini project 
class student :
    def __init__(self,name,rollno,marks):
        self.name=name
        self.rollno=rollno
        self.marks=marks
    def display(self):
        print("Name:",self.name)
        print("rollno:",self.rollno)
        print("marks:",self.marks)
    def cal_grade(self):
        if self.marks>=90:
            return "A"
        elif self.marks>=75:
            return "B"
        elif self.marks>=50:
            return "C"
        else:
            return "Fail"
class datascience(student):
    def display(self):
        print("Data science student")
        return super().display()

class computerscience(student):
    def display(self):
        print("computer science student")
        return super().display()

s1=datascience("rahul",67,83)
s2=computerscience("Arjun",2,92)
s3=datascience("mohan",3,45)
#s1.display()
#s2.display()
students = [s1, s2,s3]

for student in students:
    student.display()
    print("Grade:", student.cal_grade())
    print("----------------")