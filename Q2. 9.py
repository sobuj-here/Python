# Consider the following dataset:
# Study hours (x) ------Examination marks (y)
# 1 ------ 35
# 2 ------ 45
# 3 ------ 50
# 4 ------ 60
# 5 ------ 65
# 6 ------ 70
# 7 ------ 85
# write a Python program to create a scatter plot showing the relationship betweenstudy hours and examination marks.

import matplotlib.pyplot as plt
import numpy as np 

study_hours = np.array([1,2,3,4,5,6,7])
marks = np.array([35,45,50,60,65,70,85])

plt.scatter(study_hours,marks)
plt.xlabel("Study Hours")
plt.ylabel("Examination Marks")
plt.title("Study Hours vs Examination Marks")
plt.grid(True)
plt.show()