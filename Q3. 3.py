# Using the trained regression model from Example 2, predict the examination marks of students who study for 8 and 9 hours.

import numpy as np 
import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    "Study_Hours": [1,2,3,4,5,6,7],
    "Marks": [35,45,50,60,65,75,85]
}

df = pd.DataFrame(data)

x = df[["Study_Hours"]].to_numpy()
y = df["Marks"].to_numpy()

model = LinearRegression()
model.fit(x,y)

new_hours = np.array([[8],[9]])
predicted_marks = model.predict(new_hours)

print("Predicted Marks for 8 Hours:",round(predicted_marks[0],2))
print("Predicted Marks for 9 Hours:",round(predicted_marks[1],2))