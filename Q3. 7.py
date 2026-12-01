# Consider the following dataset containing study hours, attendence percentage, and examination maarks.
# Study hours ------Attendance(%)------Marks
# 2 ------------60---------------44
# 3 ------------70---------------53
# 4 ------------65---------------55
# 5 ------------80---------------67
# 6 ------------75---------------69
# 7 ------------90---------------81
# 8 ------------85---------------83
# 9 ------------95---------------92
# Train a multiple linear regression model and determine the regression coefficients.

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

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

print("Intercept:", round(multi_model.intercept_, 4))
print("Coefficients:", np.round(multi_model.coef_, 4))