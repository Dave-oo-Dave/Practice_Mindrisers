class FileHandler:
    def __init__(self, filename):
        self.filename = filename

    def write_file(self, text):
        with open(self.filename, "w") as file:
            file.write(text)
        print("Data written successfully.")

    def read_file(self):
        with open(self.filename, "r") as file:
            content = file.read()
        return content


# Creating object
file_obj = FileHandler("data.txt")

# Writing to file
file_obj.write_file("Hello, this is a sample text written using OOP in Python.")

# Reading from file
print("File Content:")
print(file_obj.read_file())
