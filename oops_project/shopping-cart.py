# Class to represent a product in the store
class Product:
    def __init__(self, name, price, quantity):
        self.name = name            # Name of the product
        self.price = price          # Price per unit
        self.quantity = quantity    # Available quantity in stock

    def __str__(self):
        return f'{self.name} - ${self.price} - Qty: {self.quantity}'

    # Show details of the product
    def show(self):
        print(f'Product Name: {self.name}')
        print(f'Price: ${self.price}')
        print(f'Quantity: {self.quantity}')


# Class to represent a customer
class Customer:
    def __init__(self, name):
        self.name = name  # Name of the customer

    def __str__(self):
        return f'{self.name}'  # Return customer's name as string


# Class to represent one item added to the cart (product + quantity)
class CartItem:
    def __init__(self, product, quantity):
        self.product = product    # A Product object
        self.quantity = quantity  # Quantity the customer wants to buy

    # Calculate total price for this item (product price × quantity)
    def get_total_price(self):
        return self.product.price * self.quantity


# Class to represent the entire shopping cart
class Cart:
    def __init__(self, customer):
        self.customer = customer  # A Customer object
        self.cart = []            # List to store CartItem objects

    # Add a product with quantity to the cart
    def add_to_cart(self, product, quantity):
        self.cart.append(CartItem(product, quantity))

    # Calculate total cost of all items in the cart
    def calculate_total(self):
        total_price = 0
        for item in self.cart:
            total_price += item.get_total_price()
        return total_price

    # Display the contents of the cart
    def display_cart(self):
        print(f'\n🛒 Shopping Cart for Customer: {self.customer}')
        for item in self.cart:
            print(f'{item.product.name} x {item.quantity} - ${item.get_total_price()}')
        print(f'Total: ${self.calculate_total()}')


# Create a product
p1 = Product('Laptop', 1000, 10)
p1.show()  # Show product info

# Create a customer
c1 = Customer('Sohag')

# Create a cart for the customer
cart = Cart(c1)

# Add the product to the cart
cart.add_to_cart(p1, 2)

# Display the cart with customer name
cart.display_cart()