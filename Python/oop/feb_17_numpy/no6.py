import numpy as np

# Create the array
arr = np.array([15, 62, 34, 88, 50, 51, 10, 75, 2])

# 1. Create the boolean mask
mask = arr > 50

# 2. Use the mask to replace values
arr[mask] = -1

print("")
print("Original Array:", arr)
print("Boolean Mask:", mask)
print("Resulting Array:", arr)