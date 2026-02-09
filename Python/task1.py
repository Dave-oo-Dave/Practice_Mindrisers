"""Program to create a simple calculator with addition, subtraction, multiplication, and division functions."""

a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
operation=input("Enter operation (+, -, *, /): ")
if operation == '+':
    result = a + b
    print(f"The result of {a} + {b} is {result}")
elif operation == '-':
    result = a - b
    print(f"The result of {a} - {b} is {result}")
elif operation == '*':
    result = a * b
    print(f"The result of {a} * {b} is {result}")
elif operation == '/':
    if b != 0:
        result = a / b
        print(f"The result of {a} / {b} is {result}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation. Please enter one of +, -, *, /.")

