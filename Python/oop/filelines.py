class LineCounter:
    def __init__(self, filename):
        self.filename = filename

    def count_lines(self):
        try:
            with open(self.filename, "r") as file:
                lines = file.readlines()
                return len(lines)
        except FileNotFoundError:
            return "File not found."


# Creating object
counter = LineCounter("data.txt")

# Displaying result
result = counter.count_lines()
print("Number of lines:", result)
