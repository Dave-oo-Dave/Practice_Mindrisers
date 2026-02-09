def print_even_numbers(numbers):
    for num in numbers:
        if num % 2 == 0:
            print(num)

# sample list
num_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# calling the function
print_even_numbers(num_list)
