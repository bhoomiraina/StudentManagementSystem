class Student:
   

    total_students = 0

    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks
        Student.total_students += 1

    @staticmethod
    def calculate_grade(marks):
        if marks >= 90:
            return "A+"
        elif marks >= 80:
            return "A"
        elif marks >= 70:
            return "B"
        elif marks >= 60:
            return "C"
        elif marks >= 40:
            return "D"
        else:
            return "Fail"

    @classmethod
    def get_total_students(cls):
        return cls.total_students

    def display(self):
        print("-" * 35)
        print("Roll No :", self.roll)
        print("Name    :", self.name)
        print("Marks   :", self.marks)
        print("Grade   :", Student.calculate_grade(self.marks))
        print("-" * 35)


class StudentManagement:
    """
    Handles all student management operations.
    """

    def __init__(self):
        self.students = []

    def find_student(self, roll):
        for student in self.students:
            if student.roll == roll:
                return student
        return None

    def add_student(self):

        roll = int(input("Enter Roll Number : "))

        if self.find_student(roll):
            print("Roll Number already exists.")
            return

        name = input("Enter Name : ")
        marks = int(input("Enter Marks : "))

        if marks < 0 or marks > 100:
            print("Marks should be between 0 and 100.")
            return

        student = Student(roll, name, marks)
        self.students.append(student)

        print("Student Added Successfully")

    def view_students(self):

        if len(self.students) == 0:
            print("No Students Found")
            return

        for student in self.students:
            student.display()

        print("Total Students :", Student.get_total_students())

    def search_student(self):

        roll = int(input("Enter Roll Number : "))

        student = self.find_student(roll)

        if student:
            student.display()
        else:
            print("Student Not Found")

    def update_marks(self):

        roll = int(input("Enter Roll Number : "))

        student = self.find_student(roll)

        if student:

            marks = int(input("Enter New Marks : "))

            if 0 <= marks <= 100:
                student.marks = marks
                print("Marks Updated Successfully")
            else:
                print("Invalid Marks")

        else:
            print("Student Not Found")

    def delete_student(self):

        roll = int(input("Enter Roll Number : "))

        student = self.find_student(roll)

        if student:
            self.students.remove(student)
            Student.total_students -= 1
            print("Student Deleted Successfully")
        else:
            print("Student Not Found")

    def show_topper(self):

        if len(self.students) == 0:
            print("No Students Found")
            return

        topper = self.students[0]

        for student in self.students:
            if student.marks > topper.marks:
                topper = student

        print("\nTopper Details")
        topper.display()