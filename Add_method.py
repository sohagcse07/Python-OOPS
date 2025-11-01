# Define a class named `cl`
class cl:

    # Constructor to initialize value
    def __init__(self, val):
        self.val = val

    # Overloading the `+` operator using __add__
    def __add__(self, val2):
        # Return a new object by adding current value with other's value
        return cl(self.val + val2.val)

# Creating two objects with string values
obj1 = cl("soh")
obj2 = cl("ag")

# Adding the two objects using overloaded +
obj3 = obj1 + obj2

# Output: "sohag"
print(obj3.val)

