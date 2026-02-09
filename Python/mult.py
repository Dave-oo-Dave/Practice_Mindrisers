def print_table(number):
    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")

# taking input from user
num = int(input("Enter a number: "))

# calling the function
print_table(num)
