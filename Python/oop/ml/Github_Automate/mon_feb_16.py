import numpy as np

# Example array
arr = np.arange(10)   # [0 1 2 3 4 5 6 7 8 9]

print("Original array:", arr)

# 1. Slice and print every third element starting from index 1
slice_third = arr[1::3]
print("1. Every third element from index 1:", slice_third)

# 2. Print the last 4 elements using negative indexing
last_four = arr[-4:]
print("2. Last 4 elements:", last_four)

# 3. Replace the values at even indices with -1
arr[::2] = -1
print("3. After replacing even indices with -1:", arr)

# 4. Use fancy indexing to extract values at positions [2, 4, 6, 8]
fancy_values = arr[[2, 4, 6, 8]]
print("4. Values at indices [2, 4, 6, 8]:", fancy_values)
