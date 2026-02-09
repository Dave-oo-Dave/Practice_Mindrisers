def check_palindrome(number):
    original = number
    reverse = 0

    while number > 0:
        digit = number % 10
        reverse = reverse * 10 + digit
        number //= 10

    if original == reverse:
        print("The number is a Palindrome")
    else:
        print("The number is not a Palindrome")

# taking input from user
num = int(input("Enter a number: "))

check_palindrome(num)
