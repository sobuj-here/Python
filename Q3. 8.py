# Using the model from Example 7, predict the examination marks of a student who studies for 6 hours and 80% attendance.
# Also evaluate the model on the traing dataset.

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

data = {
    "Study_Hours": [2,3,4,5,6,7,8,9],
    "Attendance": [60,70,65,80,75,90,85,95],
    "Marks": [44,53,55,67,69,81,83,92],
}

df = pd.DataFrame(data)
x = df[["Study_Hours","Attendance"]]
y = df["Marks"]

multi_model = LinearRegression()
multi_model.fit(x, y)

new_student = pd.DataFrame({"Study_Hours":[6], "Attendance": [80]})
predicted_mark = multi_model.predict(new_student)

y_pred = multi_model.predict(x)
mse = mean_squared_error(y, y_pred)
r2 = r2_score(y, y_pred)

print("Predicted Marks:",round(predicted_mark[0], 2))
print("MSE:", round(mse, 4))
print("R2 Score:", round(r2, 4))