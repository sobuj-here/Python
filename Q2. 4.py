# Create a DataFrame containing the names, studyhours,and examination marks of five students. 
# Display the DataFrame, its shape,and the first three rows.

import pandas as pd
data = {
    "Name":["Rahim","Karim","Nila","Rafi","Mina"],
    "Study_Hours": [2,3,4,5,6],
    "Marks": [45,55,65,75,85]
} 
df = pd.DataFrame(data)

print("Student Dataset:")
print(df)
print("Shape:",df.shape)
print("First three Rows:")
print(df.head(3))