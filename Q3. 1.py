# Consider the following dataset containing study hours and examination marks.
# Study hours -------Marks
# 1 -----------------35
# 2 -----------------45
# 3 -----------------50
# 4 -----------------60
# 5 -----------------65
# 6 -----------------75
# 7 -----------------85
# Write a python program to create the dataset, separate input and output variables, and display their dimensions.

import numpy as np 
import pandas as pd

data = {
    "Study_Hours": [1,2,3,4,5,6,7],
    "Marks": [35,45,50,60,65,75,85]
}

df = pd.DataFrame(data)
print("Dataset:")
print(df)

x = df[["Study_Hours"]].to_numpy()
y = df["Marks"].to_numpy()

print("Input Features:")
print(x)
print("Target Values:")
print(y)
print("Shape of X:",x.shape)
print("Shape of y:",y.shape)