#student performance management systyem:
class student:
    def __init__(self,name,rollno,marks):
        self.name=name
        self.rollno=rollno
        self.marks=marks

    def calculate_total(self):
        return sum(self.marks)
    def calculate_average(self):
        return sum(self.marks)/len(self.marks)
    def calculate_grade(self):
        total=self.calculate_total()
        avg=self.calculate_average()
        if avg>=90 :
              return "Grade: A"
        elif avg>=80:
              return"Grade: B"
        elif avg>=70:
              return"Grade: C"
        elif avg>=60:
              return"Grade: D"
        else:
              return"FAIL"

    def display_details(self):
        print ("std Name:",self.name)
        print ("std rollno:",self.rollno)
        print ("std marks:",self.marks)
        # print("Total Marks:", self.calculate_total())
        # print("Average Marks:", round(self.calculate_average(), 2))
        # print("Grade:", self.calculate_grade())
        


s1=student('Rahul',101,[80,56,70])
s1.display_details()
print(s1.calculate_total())
print(s1.calculate_average())
print(s1.calculate_grade())

    


        
