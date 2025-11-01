# Class 1: Car
class Car:

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def Move(self):
        print("Drive!")  # Specific movement for a car


# Class 2: Boat
class Boat:

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def Move(self):
        print("Sail!")  # Specific movement for a boat


# Class 3: Plane
class Plane:

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def Move(self):
        print("Fly!")  # Specific movement for a plane


# Creating one object of each class
car1 = Car("Ford", "Mustang")
boat1 = Boat("Ibiza", "Touring 20")
plane1 = Plane("Boeing", "747")

# ===============================
# 🔄 Polymorphism in Action:
# All classes have a Move() method.
# We loop through each object and call Move() — Python calls the correct one based on object type.
# ===============================
for x in (car1, boat1, plane1):
    x.Move()

# ✅ Output:
# Drive!
# Sail!
# Fly!
