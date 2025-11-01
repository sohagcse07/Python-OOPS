# Import abstract base class (ABC) and abstractmethod decorator
from abc import ABC, abstractmethod

# ==========================
# Abstract Base Class: Employee
# ==========================
class Employee(ABC):
    def __init__(self, emp_name, emp_id):
        # Initializing common attributes for all employees
        self.employee_name = emp_name
        self.employee_id = emp_id

    @abstractmethod
    def calculat_salary(self):
        # Abstract method — must be implemented by all subclasses
        pass

    @abstractmethod
    def display(self):
        # Abstract method — forces all subclasses to provide a display format
        pass


# ==========================
# Subclass: FullTime
# ==========================
class FullTime(Employee):
    def __init__(self, emp_name, emp_id, monthly_salary):
        # Initialize base class attributes using super()
        super().__init__(emp_name, emp_id)
        self.monthly_salary = monthly_salary

    def calculat_salary(self):
        # Salary for full-time employee is fixed monthly
        return self.monthly_salary

    def display(self):
        # Display full-time employee info
        print(f"Full-time employee: {self.employee_name}, ID: {self.employee_id}, Salary: {self.monthly_salary}")


# ==========================
# Subclass: PartTime
# ==========================
class PartTime(Employee):
    def __init__(self, emp_name, emp_id, work_hours, hourly_rate):
        # Initialize base class attributes using super()
        super().__init__(emp_name, emp_id)
        self.work_hours = work_hours
        self.hourly_rate = hourly_rate

    def calculat_salary(self):
        # Salary = total hours worked × hourly rate
        return self.work_hours * self.hourly_rate

    def display(self):
        # Display part-time employee info including hourly details
        print(
            f"Part-time employee: {self.employee_name}, ID: {self.employee_id}, "
            f"Hourly Rate: {self.hourly_rate}, Hours Worked: {self.work_hours}, "
            f"Salary: {self.calculat_salary()}"
        )


# ==========================
# Creating Employee Objects
# ==========================

# Create a full-time employee object
emp1 = FullTime("Sohag", 101, 50000)

# Create a part-time employee object
emp2 = PartTime("Rahim", 102, 20, 120)

# Store both in a list (polymorphism in action)
employees = [emp1, emp2]

# Loop through all employees and call display()
# Python will automatically call the correct version based on object type
for emp in employees:
    emp.display()
