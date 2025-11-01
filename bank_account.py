# Class representing a bank account
class BankAccount:

    # Constructor with a default balance (default is 0)
    def __init__(self, balance=0):
        self.__balance = balance  # Private attribute using double underscore (Encapsulation)

    # Method to deposit money into the account
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Your deposit amount: {amount:.2f}")  # formatted to 2 decimal places
        else:
            print("Deposit amount must be positive")

    # Method to withdraw money from the account
    def Witdraw(self, amount):
        if amount > 0:
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"Withdraw amount is: {amount:.2f}")
            else:
                print("Insufficient balance.")
        else:
            print("Withdrawal amount must be positive.")

    # Method to check balance (public getter for private variable)
    def Get_balance(self):
        return self.__balance


# Creating a BankAccount object with initial balance of 200
account = BankAccount(200)

# Deposit 50 into the account
account.deposit(50)  # Output: Your deposit amount: 50.00

# Try to withdraw 300 (more than balance) → Should print insufficient balance
account.Witdraw(300)

# Check current balance
print(f"Your current balance is: {account.Get_balance()}")  # Output: 250

# Withdraw 29 (valid)
account.Witdraw(29)  # Output: Withdraw amount is: 29.00




# ✅ What is Encapsulation?
# Encapsulation is one of the fundamental principles of OOP (Object-Oriented Programming).
# It refers to **binding data (attributes)** and **methods (functions)** that work on that data within a class,
# and **restricting direct access** to some components for security and control.

# ✅ How Encapsulation Works in Python:
# - Python doesn't have strict private variables like some other languages,
#   but it uses naming conventions to achieve encapsulation.

# Example:
# self.__balance = 100
# → The double underscore prefix `__balance` makes it a *private* attribute.
#   This means it can't be accessed directly from outside the class (like account.__balance).
#   It can only be accessed or modified using **public methods** like:
#   - deposit()
#   - withdraw()
#   - get_balance()

# ✅ Why Encapsulation is Useful:
# - It hides internal object details.
# - Prevents accidental changes to critical data.
# - Enforces validation rules (e.g., can't withdraw more than available balance).
# - Makes the class easier to maintain and modify without affecting other parts of the program.
