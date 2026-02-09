class PrimeChecker:
    def __init__(self, number):
        self.number = number

    def is_prime(self):
        if self.number <= 1:
            return False
        
        for i in range(2, int(self.number ** 0.5) + 1):
            if self.number % i == 0:
                return False
        
        return True


# Taking input from user
num = int(input("Enter a number: "))

# Creating object
checker = PrimeChecker(num)

# Displaying result
print(checker.is_prime())
