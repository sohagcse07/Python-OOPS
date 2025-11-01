# Import ABC to define an Abstract Base Class
from abc import ABC

# ===============================
# OOP Concept: Abstraction
# ===============================
# 👉 Abstraction means hiding complex internal details
#    and showing only the necessary features to the user.
# 👉 In Python, Abstraction is done using abstract base classes (ABC)
#    and abstract methods (requires the `abc` module).
# 👉 You can't create objects from a fully abstract class if it has abstract methods.
# 👉 Purpose: Focus only on *what* the object does, not *how* it does it.

# This is an Abstract Base Class
# It doesn't yet have abstract methods, but it sets the foundation for abstraction.
class Car(ABC):  # ABC means it's meant to be a base class for other car types

    # Constructor (used to initialize object attributes)
    def __init__(self, model, brand, year):
        self.model = model
        self.brand = brand
        self.year = year
        self.engine_start = True  # Engine state is True by default

    # Method to start engine
    def StartEngine(self):
        if not self.engine_start:
            print(f"Start the engine of {self.model}'s car")
            self.engine_start = True
        else:
            print("Engine is already running")

# Object creation (instantiating the class)
car1 = Car("Mustang", "Ford", 1999)

# Method call
car1.StartEngine()
