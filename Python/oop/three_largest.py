class LargestNumber:
    def __init__(self, num1, num2, num3):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3

    def find_largest(self):
        if self.num1 >= self.num2 and self.num1 >= self.num3:
            return self.num1
        elif self.num2 >= self.num1 and self.num2 >= self.num3:
            return self.num2
        else:
            return self.num3


# Taking input from user
n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))
n3 = float(input("Enter third number: "))

# Creating object
numbers = LargestNumber(n1, n2, n3)

# Displaying result
print("The largest number is:", numbers.find_largest())
