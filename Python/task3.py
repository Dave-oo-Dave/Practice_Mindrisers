"""Program to find largest and smallest number in a list of numbers."""
a=int(input("Enter num 1 :"))
b=int(input("Enter num 2 :"))
c=int(input("Enter num 3 :"))
if (a>=b) and (a>=c):
    largest=a
elif (b>=a) and (b>=c):
    largest=b
else:
    largest=c
if (a<=b) and (a<=c):
    smallest=a
elif (b<=a) and (b<=c):
    smallest=b
else:
    smallest=c
print(f"The largest number is {largest}")
print(f"The smallest number is {smallest}")