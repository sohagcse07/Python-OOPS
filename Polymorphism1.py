# =============================
# 🔷 Base Class: Car (acts like a general Vehicle here)
# =============================
class Car:

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def Move(self):
        print("Drive!")  # Default movement for base Car


# =============================
# 🔶 Subclass: Boat (inherits from Car)
# =============================
class Boat(Car):

    def Move(self):
        print("Sail!")  # Overrides Move() for boat-specific behavior


# =============================
# 🔶 Subclass: Plane (inherits from Car)
# =============================
class Plane(Car):

    def Move(self):
        print("Fly!")  # Overrides Move() for plane-specific behavior


# =============================
# 🔁 Create objects of each class
# =============================
car1 = Car("Ford", "Mustang")            # Base class object
boat1 = Boat("Ibiza", "Touring 20")      # Subclass object
plane1 = Plane("Boeing", "747")          # Subclass object

# =============================
# 🔁 Loop through all objects and call Move()
# ✅ This is Runtime Polymorphism: same method name, different behavior
# =============================
for x in (car1, boat1, plane1):
    x.Move()         # Calls the correct Move() method based on object type
    print(x.brand)   # Prints brand of each vehicle
