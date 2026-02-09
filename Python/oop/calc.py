class Calculator:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def add(self):
        return self.num1 + self.num2

    def subtract(self):
        return self.num1 - self.num2

    def multiply(self):
        return self.num1 * self.num2

    def divide(self):
        if self.num2 == 0:
            return "Division by zero is not allowed."
        return self.num1 / self.num2


# Taking input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Creating object
calc = Calculator(num1, num2)

# Displaying results
print("Sum:", calc.add())
print("Difference:", calc.subtract())
print("Product:", calc.multiply())
print("Division:", calc.divide())
