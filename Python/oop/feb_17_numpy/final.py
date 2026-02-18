import numpy as np

# 1. Create a 3D array of shape (3, 4, 5) with random integers [1, 100]
np.random.seed(42) # Keeping results consistent
array_3d = np.random.randint(1, 101, size=(3, 4, 5))

print("")
print("--- Original Array ---")
print(array_3d)

# 2. Replace all elements greater than the mean of the entire array with 0
print("")
array_mean = array_3d.mean()
array_3d[array_3d > array_mean] = 0

print("")
print(f"\n--- Array after replacing elements > Mean ({array_mean:.2f}) with 0 ---")
print(array_3d)

# 3. Calculate the sum along axis=1 
# (Sums the 4 rows for each of the 5 columns in each depth slice)
sum_axis_1 = np.sum(array_3d, axis=1)

print("")
print("\n--- Sum along axis=1 (Shape: 3x5) ---")
print(sum_axis_1)

# 4. Extract a new 2D array with only the first and last columns
# We take all slices, all rows, and columns 0 and -1
extracted_cols = array_3d[:, :, [0, -1]]

# To make it a "true" 2D array, we flatten the slice and row dimensions
final_2d_array = extracted_cols.reshape(-1, 2)

print("")
print("\n--- Final 2D Array (First and Last Columns) ---")
print(final_2d_array)