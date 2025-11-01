# Component class: meant to be used inside another class
class Component:

    def __init__(self):
        print('Component class object created...')

    def m1(self):
        print('Component class m1() method executed...')


# Composite class: uses Component class (composition)
class Composite:

    def __init__(self):
        self.obj = Component()  # Creating a Component object inside Composite

    def m2(self):
        print('Composite class m2() method executed...')
        self.obj.m1()  # ✅ Calling m1() method from the Component object


# Create object of Composite class
obje2 = Composite()

# Call m2(), which internally calls Component.m1()
obje2.m2()
