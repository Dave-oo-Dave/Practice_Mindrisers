#Create an array of 10 random floats between 0 and 1, and round to 2 decimal places.
import numpy as np
newarray = np.random.rand(10).reshape(2, 5)
newarray = np.round(newarray, 2)
print(newarray)

