#Task 4 – Polymorphism
class Data_science_std():
    def course_details(self,course):
        self.course=course
        print("Course for ds:",self.course)

class Computer_science_std():
    def course_details(self,course):
        self.course=course
        print("Course for cs:",self.course)
ds=Data_science_std()
cs=Computer_science_std()
ds.course_details("MPC")
cs.course_details("python")
#students = [ds, cs]
#for student in students:
#    student.course_details("Python")
#   student.course_details("dsa")