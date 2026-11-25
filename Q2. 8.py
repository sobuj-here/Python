# Consider the examination marks of 15 students:
# X = [45,50,55,60,65,70,75,80,85,90,55,65,75,85,95].
# Write a Python program to display their frequency distribution using a histogram.

import matplotlib.pyplot as plt

marks = [45,50,55,60,65,70,75,80,85,95,55,65,75,85,95]

plt.hist(marks,bins=5, edgecolor="black")
plt.xlabel("Examination Marks")
plt.ylabel("Frequency")
plt.title("Distribution of examination marks")
plt.show()