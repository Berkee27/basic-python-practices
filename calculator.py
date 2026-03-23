import math

def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b
def power(a, b):
    return a ** b
def sqrt(a):
    if a <= 0:
        return "Error: Square root of 0"
    return math.sqrt(a)
def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please try again.")

def calculator():
    while True:
        print("\n--- Calculator ---")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("5. Power (**)")
        print("6. Square Root (√)")
        print("7. Exit")

        choice = input("Choose operation: ")

        if choice == "7":
            print("Goodbyee!")
            break
        if choice in ["1", "2", "3", "4", "5"]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        if choice == "1":
            print("Result: ", add(a, b))
        elif choice == "2":
            print("Result: ", subtract(a, b))
        elif choice == "3":
            print("Result: ", multiply(a, b))
        elif choice == "4":
            print("Result: ", divide(a, b))
        elif choice == "5":
            print("Result: ", power(a, b))
        elif choice == "6":
            a = float(input("Enter number: "))
            print("Result: " , sqrt(a))
        else:
            print("Invalid input. Please try again.")
calculator()

