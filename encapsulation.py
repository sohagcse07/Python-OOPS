# ================================
# 📂 Public Class Example
# ================================
class Public:

    def __init__(self, name, age):
        self.name = name  # ✅ Public attribute
        self.age = age    # ✅ Public attribute

    def display(self):    # ✅ Public method
        print(self.name, "", self.age)

# Create object of Public class
obj = Public("Sohag", 22)
obj.display()            # ✅ Accessible outside the class
print(obj.name)          # ✅ Direct access (public)


# ================================
# 🛡️ Protected Class Example
# ================================
class Protected:

    def __init__(self, name, age):
        self._name = name  # ⚠️ Protected attribute (single underscore)
        self._age = age    # ⚠️ Still accessible but by convention should be treated as protected

# Subclass accessing protected members
class Subclass(Protected):

    def display(self):
        print(self._name, "", self._age)  # ✅ Accessible in subclass

obj1 = Subclass("Sabiya", 19)
obj1.display()  # ✅ Protected attributes accessed in child class


# ================================
# 🔒 Private Class Example
# ================================
class Private:

    def __init__(self):
        self.__name = "Hira"  # 🔒 Private attribute (double underscore)
        self.__age = 17       # 🔒 Not accessible directly outside the class

    def display(self):
        return self.__name, self.__age  # ✅ Can be accessed through a method

obj2 = Private()
print(obj2.display())       # ✅ Accessing private data via public method
# print(obj2.__name)        # ❌ Error: AttributeError (cannot access private member)
