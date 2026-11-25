# Consider a dataset containing study hours and examination marks of five students. 
# Calculate the avarage marks, maximum marks, minimum marks, and create a new column indicating whether each student passed or failed. 
# The passing mark is 50. 

import pandas as pd
data = {"Study_Hours": [2,3,4,5,6],"Marks": [45,55,65,75,85]}

df = pd.DataFrame(data)

print("Avarage Marks:",df["Marks"].mean())
print("Maximum Marks:",df["Marks"].max())
print("Minimum Marks:",df["Marks"].min())

df["Result"] = ["Pass"if mark >= 50 else "Fail" for mark in df["Marks"]]
print(df)