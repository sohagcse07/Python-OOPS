# Product class handles individual product details
class Product:

    def __init__(self, product_name, price, quanty):
        self.__product_name = product_name       # Private attribute
        self.__product_price = price             # Private attribute
        self.product_quantity = quanty           # Public attribute

    # Getter for product name
    def product_name(self):
        return self.__product_name

    # Getter for price
    def price(self):
        return self.__product_price

    # Calculates total price for this product
    def total_price(self):
        return self.__product_price * self.product_quantity

    # String representation when print(product) is called
    def __str__(self):
        return f"{self.__product_name}: ${self.__product_price} x {self.product_quantity} = ${self.total_price()}"
    

# Shopping cart class (composition: uses Product class objects)
class Shopping:

    def __init__(self):
        self.products = []  # List to store added Product objects

    def add_product(self, product):
        self.products.append(product)
        print(f"{product.product_name()} added to cart")

    def remove_product(self, product_name):
        for i in self.products:
            # Compare using the getter method
            if i.product_name().lower() == product_name.lower():
                self.products.remove(i)
                print(f"{product_name} removed")
                return
        print("Product not found")

    def calculate_total(self):
        return sum(product.total_price() for product in self.products)

    def display(self):
        if not self.products:
            print("Your cart is empty")
        else:
            print("\n🛒 Your Shopping Cart:")
            for i in self.products:
                print(i)
            print(f"\n💰 Total Amount: ${self.calculate_total()}")
        

# ----------------------------
# Testing the shopping system
# ----------------------------
cart = Shopping()

# Create product instances
p1 = Product("Laptop", 1000, 1)
p2 = Product("Mouse", 25, 2)
p3 = Product("Keyboard", 50, 1)

# Add products to cart
cart.add_product(p1)
cart.add_product(p2)
cart.add_product(p3)

# Display all items and total
cart.display()

# Remove an item
cart.remove_product("Mouse")

# Display updated cart
cart.display()
