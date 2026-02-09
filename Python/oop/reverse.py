class ReverseNumber:
    def __init__(self, number):
        self.number = number

    def reverse(self):
        num = self.number
        reversed_num = 0

        while num > 0:
            digit = num % 10
            reversed_num = reversed_num * 10 + digit
            num = num // 10

        return reversed_num


# Taking input from user
num = int(input("Enter a number: "))

# Creating object
obj = ReverseNumber(num)

# Displaying result
print("Reversed number:", obj.reverse())
