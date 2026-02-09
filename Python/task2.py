"""A program to ask for two numbers and perform all operations on them."""

a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
sum_result = a + b
diff_result = a - b
prod_result = a * b
if b != 0:
    div_result = a / b
    print(f"The result of {a} + {b} is {sum_result}")
    print(f"The result of {a} - {b} is {diff_result}")
    print(f"The result of {a} * {b} is {prod_result}")
    print(f"The result of {a} / {b} is {div_result}")
else:
    print(f"The result of {a} + {b} is {sum_result}")
    print(f"The result of {a} - {b} is {diff_result}")
    print(f"The result of {a} * {b} is {prod_result}")
    print("Error: Division by zero is not allowed.")    

