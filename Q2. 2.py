# Consider the arrays 
# A = [2,4,6,8], B = [1,3,5,7]
# Write a Python program to calculate their sum, difference, element-wise product, and the square of each element of A.

import numpy as np

A = np.array([2,4,6,8])
B = np.array([1,3,5,7])

print("Addition:",A+B)
print("Subtraction:",A-B)
print("Multiplication:",A*B)
print("Square of A:",A**2)
print("Sum of A:",np.sum(A))