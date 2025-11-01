# =====================
# Class 1: myclass
# =====================
class myclass:

    x = 45  # Class variable (shared by all objects)

    def __init__(me):  # 'me' is just like 'self', can be any name
        name = "sohag"         # This is a local variable, not used outside
        me.roll = 677690       # Instance variable
        me.name = "sohag"      # Instance variable
        me.marks = 3.45        # Instance variable

# Creating an object of myclass
p1 = myclass()

# Accessing instance and class variables
print(p1.name, p1.marks, p1.x)  # Output: sohag 3.45 45


# =====================
# Class 2: person
# =====================
class person:

    def __init__(self, name, age):
        self.name = name  # Instance variable
        self.age = age    # Instance variable

# Creating an object of person
p2 = person("John", 23)

# Accessing attributes
print(p2.name, p2.age)  # Output: John 23


# =====================
# Class 3: student
# =====================
class student:

    def __init__(self, name, roll, age, marks):
        self.name = name
        self.roll = roll
        self.age = age
        self.mark = marks

    def study(self):
        print("I am " + self.name + " studying")  # Prints studying message

    def play(self):
        print("Now I am going to play")  # Prints playing message

# Creating an object of student
s1 = student("Sohag", 677690, 22, 3.45)

# Accessing attributes and calling methods
print(s1.name)       # Output: Sohag
s1.study()           # Output: I am Sohag studying
s1.play()            # Output: Now I am going to play
