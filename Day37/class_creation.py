#Task 1 – Create a Student class
#Task 2 – Add a grade method
class student:
    def __init__(self,name,rollno,marks):
        self.name=name
        self.rollno=rollno
        self.marks=marks
    def display(self):
        print("Name:",self.name)
        print("Rollno:",self.rollno)
        print("Marks:",self.marks)
    def calculate_grade(self):
          if self.marks>=90 and self.marks<=100:
              print("Grade: A")
          elif self.marks<90 and self.marks>=75:
              print("Grade: B")
          elif self.marks<75 and self.marks>=50:
              print("Grade: C")
          else:
              print("FAIL")

s1=student("mohan",45,69)#obj for class
s2=student("rahul",23,87)
s1.display()#method calling 
s1.calculate_grade()
s2.display()
s2.calculate_grade()
