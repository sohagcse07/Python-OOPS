# -----------------------------------------------
# Without __str__ method, printing an object shows
# the default representation like <__main__.Person1 object at 0x...>
# -----------------------------------------------
class Person1:

    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person1("jhone", 22)
print(p1)  # Output: something like <__main__.Person1 object at 0x7f...>

# -----------------------------------------------
# With __str__ method, we define a human-readable
# string representation for the object
# -----------------------------------------------
class Person2:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        # Return a formatted string when the object is printed
        s1 = f"{self.name} ({self.age})"
        return s1

p2 = Person2("jhone", 22)
print(p2)  # Output: jhone (22)
