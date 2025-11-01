# Base class
class Animal:

    # Method to be overridden — acts like an interface
    def make_sound(self):
        pass  # No implementation here (used for abstraction/polymorphism)


# Child class overriding the make_sound() method
class Dog(Animal):

    def make_sound(self):
        print("Bark")  # Specific sound for Dog


# Another child class overriding the same method
class Cat(Animal):

    def make_sound(self):
        print("Meow")  # Specific sound for Cat


# Creating instances
dog1 = Dog()
cat1 = Cat()

# Calling overridden methods — this is Runtime Polymorphism
dog1.make_sound()  # Output: Bark
cat1.make_sound()  # Output: Meow
