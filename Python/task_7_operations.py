"""Program to ask two numbers and perform operations on them using functions."""
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero is not allowed."
print(f"The result of {num1} + {num2} is {add(num1, num2)}")
print(f"The result of {num1} - {num2} is {subtract(num1, num2)}")
print(f"The result of {num1} * {num2} is {multiply(num1, num2)}")
print(f"The result of {num1} / {num2} is {divide(num1, num2)}")