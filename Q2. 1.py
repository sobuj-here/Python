# Create a one--dimensional NumPy array containing five observations and a two-dimensional array representing a matrix.
# Display their elements, shapes, and dimensions.

import numpy as np
# 1D Array
x = np.array([10,20,30,40,50])
print("1D Array:",x)
print("Frist Element:",x[0],"\nLast Element:",x[-1])
print("Shape:",x.shape)
print("Dimension:",x.ndim)

# 2D Array
A = np.array([[1,2,3],[4,5,6]])
print("2D Array:",A)
print("Shape:",A.shape)
print("Dimension:",A.ndim)
print("Total Element:",A.size)