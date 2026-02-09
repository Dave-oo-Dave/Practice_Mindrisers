class DivisibleByFive:
    def __init__(self, start, end):
        self.start = start
        self.end = end

    def print_numbers(self):
        for num in range(self.start, self.end + 1):
            if num % 5 == 0:
                print(num)


# Creating object for range 1 to 100
obj = DivisibleByFive(1, 100)

# Calling method
obj.print_numbers()
