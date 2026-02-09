class Factorial:
    def __init__(self, number):
        self.number = number

    def calculate(self):
        if self.number < 0:
            return "Factorial is not defined for negative numbers."
        
        result = 1
        for i in range(1, self.number + 1):
            result *= i
        
        return result


# Taking input from user
num = int(input("Enter a number: "))

# Creating object
fact = Factorial(num)

# Displaying result
print("Factorial:", fact.calculate())
