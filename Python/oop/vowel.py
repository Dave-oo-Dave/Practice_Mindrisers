class VowelCounter:
    def __init__(self, text):
        self.text = text

    def count_vowels(self):
        vowels = "aeiouAEIOU"
        count = 0

        for char in self.text:
            if char in vowels:
                count += 1

        return count


# Taking input from user
user_input = input("Enter a string: ")

# Creating object
vc = VowelCounter(user_input)

# Displaying result
print("Number of vowels:", vc.count_vowels())
