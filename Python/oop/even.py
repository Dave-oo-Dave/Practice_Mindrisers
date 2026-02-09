class NumberChecker:
    def __init__(self, number):
        self.number = number

    def check_even_odd(self):
        if self.number % 2 == 0:
            return "The number is Even."
        else:
            return "The number is Odd."


# Taking input from user
num = int(input("Enter a number: "))

# Creating object
checker = NumberChecker(num)

# Display result
print(checker.check_even_odd())
