# Using the trained regression model, plot the actual examination marks and the fitted regression line.

import matplotlib.pyplot as plt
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

y_pred = model.predict(x)

plt.scatter(x[:, 0], y, color= "blue",label = "Actual Data")
plt.plot(x[:, 0],y_pred, color = "red",label="Regression Line")
plt.xlabel("Study Hours")
plt.ylabel("Examination Marks")
plt.title("Simple Linear Regression")
plt.legend()
plt.grid()
plt.show()