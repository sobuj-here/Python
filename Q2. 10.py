# Consider the following observations:
# Study hours ----- Examination marks
# 1 ------ 40
# 2 ------ 50
# 3 ------ 60
# 4 ------ 70
# 5 ------ 80
# Write a Python program to create a pandas DataFrame, separate the independent and dependent variables, and convert them into NumPy arrays suitable for machine learning.

import numpy as np
import pandas as pd
data = {"Study_Hours": [1,2,3,4,5,], "Marks": [40,50,60,70,80]}

df = pd.DataFrame(data)
print("Dataset:")
print(df)

x = df["Study_Hours"].to_numpy().reshape(-1,1)
y = df["Marks"].to_numpy()

print("Input Features:")
print(x)
print("Target Values:")
print(y)
print("Shape of X:",x.shape)
print("Shape of y:",y.shape)