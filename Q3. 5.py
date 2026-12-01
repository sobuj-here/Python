# Evaluate the regression model from Example 2 using Mean Squared Error and R^2 score on the traing observations.

import matplotlib.pyplot as plt
import numpy as np 
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

data = {
    "Study_Hours": [1,2,3,4,5,6,7],
    "Marks": [35,45,50,60,65,75,85]
}

df = pd.DataFrame(data)

x = df[["Study_Hours"]].to_numpy()
y = df["Marks"].to_numpy()

model = LinearRegression()
model.fit(x,y)

y_pred = model.predict(x) 
mse = mean_squared_error(y, y_pred)
r2 = r2_score(y, y_pred)

print("Mean Squared Error:",round(mse, 4))
print("R2 Score:",round(r2, 4))