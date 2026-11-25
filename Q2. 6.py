# Write a Python program to plot the quadratic function y = x^2
# for x = 0,1,2,3,4,5.

import matplotlib.pyplot as plt
import numpy as np 

x = np.array([0,1,2,3,4,5])
y = x**2

plt.plot(x,y, marker="o")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.title("Graph of y =  X^2")
plt.grid(True)
plt.show()