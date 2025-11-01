from abc import ABC  # You imported ABC but not using abstractmethod, so this import isn't necessary right now

# Base class: Car
# This class acts like a general blueprint for all car types
class Car:

    # Constructor to initialize common properties
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    # This method is meant to be overridden by child classes
    def printDetails(self):
        pass  # No implementation here — subclasses must define their own

    # Common method: every car can accelerate
    def acceclerate(self):
        print("Speed up!")

    # Common method: every car can apply brake
    def brak_applied(self):
        print("Car Stopped")


# Child class: Hatchback
# Inherits from Car and provides its own version of printDetails and SunRof
class Hatchback(Car):

    # Overriding printDetails method to show car info
    def printDetails(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)

    # Additional feature: SunRof (not available for Hatchback)
    def SunRof(self):
        print("Not Having this Feature")


# Child class: SUV
# Inherits from Car and provides its own version of printDetails and SunRof
class SUV(Car):

    # Overriding printDetails method
    def printDetails(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)

    # Additional feature: SunRof (available in SUV)
    def SunRof(self):
        print("Available")


# Creating a Hatchback object
car1 = Hatchback("Maruti", "Alto", "2022")

# Calling methods on the object
car1.printDetails()      # This will call the Hatchback version of printDetails()
car1.acceclerate()       # This method is inherited from Car
car1.SunRof()            # This method is defined in Hatchback
