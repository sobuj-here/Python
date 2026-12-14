# Consider the examination marks X = [60,70,80,90,100]
# Write a Python program to calculate the mean,population variance, population standard deviation, minimum, and maximum marks.

import numpy as np
marks = np.array([60,70,80,90,100])

print("Mean:",np.mean(marks))
print("Varience:",np.var(marks))
print("Standard Deviation:",np.std(marks))
print("Minimum:",np.min(marks))
print("Maximum:",np.max(marks))