"""Program to find the largest and smallest numbers among three given numbers using functions"""
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))
def find_largest(a, b, c):
    if (a >= b) and (a >= c):
        return a
    elif (b >= a) and (b >= c):
        return b
    else:
        return c
def find_smallest(a, b, c):
    if (a <= b) and (a <= c):
        return a
    elif (b <= a) and (b <= c):
        return b
    else:
        return c
largest = find_largest(num1, num2, num3)
smallest = find_smallest(num1, num2, num3)
print(f"The largest number is {largest}")
print(f"The smallest number is {smallest}")