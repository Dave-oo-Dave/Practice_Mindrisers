def check_odd_even(number):
    if number % 2 == 0:
        print("The number is Even")
    else:
        print("The number is Odd")

# taking input from user
num = int(input("Enter a number: "))

# calling the function
check_odd_even(num)
