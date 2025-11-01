# Parent class (Base class)
class Person:

    # Constructor (__init__ method) to initialize attributes

    def __init__ ( self , name , age, marks , roll ):

        self.name = name
        self.age = age
        self.roll = roll
        self.marks = marks
    
     # __str__ method to return a string representation when print(obj) is used
    def __str__(self):
        
        return(F"my name is:{self.name} , age = {self.age} , roll = {self.roll} , cgp = {self.marks} ")
    

# Creating an object of the Person class
obj1 = Person( "sohag" , 22 , 3.45 , 67760 )

print(obj1) # This will print the string representation of obj1

# Inheriting Person class without adding extra functionality
class Student1(Person):
    pass # This means Student1 has all the features of Person but adds nothing new



# Student class inherits from Person and adds extra attributes and methods
class Student(Person):

    def __init__ ( self , name , roll , marks , age , hight , year ):
        # Calling the constructor of the parent class (Person) using super()
        super().__init__(  name , age , marks , roll )  # Ensure correct order of parameters

        # Additional attributes unique to Student class
        self.hight = hight
        self.graduation_yer = year

    # Custom method for Student class
    def Welcom ( self ):
        print(f"wellcom to: {self.name} , your hight = {self.hight} , graduation_year = {self.graduation_yer}")

# Creating an object of Student class
obj2 = Student("jhon" , 67769 , 4.00 , 33 , "5'5" ,2021 )

print(obj2)# This will use the __str__ method from Person


# Calling the custom welcome method
obj2.Welcom()

# Creating an object of Student1 (which behaves just like Person)
obj3 = Student1("saba" , 19 , 3.88 , 677690)

print(obj3) # This will also use the __str__ method from Person


