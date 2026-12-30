
import csv

# Student Class
class Student:
    def __init__(self, name, rollno, marks):
        self.name = name
        self.rollno = rollno
        self.marks = marks

    def total(self):
        return sum(self.marks)

    def average(self):
        return self.total() / len(self.marks)

    def grade(self):
        avg = self.average()

        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"

    def display(self):
        print("\nName:", self.name)
        print("Roll Number:", self.rollno)
        print("Marks:", self.marks)
        print("Total:", self.total())
        print("Average:", round(self.average(), 2))
        print("Grade:", self.grade())


# Student List
students = []


# Add Student
def add_student():
    try:
        name = input("Enter name: ")
        rollno = int(input("Enter roll number: "))

        marks = []

        for i in range(3):
            mark = int(input("Enter marks: "))
            marks.append(mark)

        s = Student(name, rollno, marks)
        students.append(s)

        print("Student added successfully!")

    except ValueError:
        print("Please enter valid numbers")


# Display Students
def display_students():
    if len(students) == 0:
        print("No student records")
    else:
        for s in students:
            s.display()


# Search Student
def search_student():
    rollno = int(input("Enter roll number: "))

    for s in students:
        if s.rollno == rollno:
            s.display()
            return

    print("Student not found")


# Save Students
def save_students():
    with open("students.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Name", "Roll No", "Marks"])

        for s in students:
            writer.writerow([s.name, s.rollno, s.marks])

    print("Records saved successfully!")


# Main Program
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Save Records")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()

        elif choice == 2:
            display_students()

        elif choice == 3:
            search_student()

        elif choice == 4:
            save_students()

        elif choice == 5:
            save_students()
            print("Thank you!")
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Enter a valid choice")
