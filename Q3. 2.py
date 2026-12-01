# Using the dataset from Example 1, train a simple linear regression model and determine the estimated intercept and slope.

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
print("Intercept:",round(model.intercept_,4))
print("Slope:",round(model.coef_[0],4))