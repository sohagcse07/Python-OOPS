# ==========================
# Base Class: Student
# ==========================
class Student:

    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.mark = marks  # storing marks

    # Method to calculate grade based on marks
    def calculat_grad(self):
        if 80 <= self.mark <= 100:
            return "A+"
        elif 70 <= self.mark <= 79:
            return "A"
        elif 60 <= self.mark <= 69:
            return "A-"
        elif 50 <= self.mark <= 59:
            return "B"
        elif 40 <= self.mark <= 49:
            return "C"
        elif 33 <= self.mark <= 39:
            return "D"
        else:
            return "F"

    # Method to print student details
    def details_student(self):
        print(f"Name: {self.name}, Age: {self.age}, Marks: {self.mark}, Grade: {self.calculat_grad()}")


# ==========================
# Subclass: HighSchoolStudent
# ==========================
class HighSchoolStudent(Student):

    def __init__(self, name, age, marks, school_name):
        # Initialize base class using super()
        super().__init__(name, age, marks)
        self.school_name = school_name

    # Overriding details_student to add school info
    def details_student(self):
        super().details_student()  # Call base method
        print(f"School: {self.school_name}")


# ==========================
# Subclass: CollegeStudent
# ==========================
class CollegeStudent(Student):

    def __init__(self, name, age, marks, college_name):
        # Initialize base class using super()
        super().__init__(name, age, marks)
        self.college_name = college_name

    # Overriding details_student to add college info
    def details_student(self):
        super().details_student()  # Call base method
        print(f"College: {self.college_name}")


# ==========================
# Object Creation and Method Calls
# ==========================

# Create a CollegeStudent object
cl = CollegeStudent("Sohag", 22, 66, "BBPI")
cl.details_student()

# Create a HighSchoolStudent object
hs = HighSchoolStudent("Rahim", 18, 88, "Comilla High School")
hs.details_student()
