#.Find all even numbers in the array [1, 3, 6, 9, 12, 15] using Boolean indexing

import numpy as np

# Create the array
arr = np.array([1, 3, 6, 9, 12, 15])

# Create a boolean mask where True indicates an even number
mask = (arr % 2 == 0)

# Apply the mask to the array to filter the results
even_numbers = arr[mask]

print(f"Original array: {arr}")
print(f"Boolean mask: {mask}")
print(f"Even numbers: {even_numbers}")

