# Create a dataset containing study hours and examination marks.
# Divide the dataset into training and testing sets, train a linear regression model and evaluate its performance.

import numpy as np
from sklearn.linear_model import LinearRegression 
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

x = np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])
y = np.array([32,38,45,49,56,63,68,76,81,89])

# Split the dataset
x_train, x_test, y_train, y_test = train_test_split(
    x,y,test_size = 0.2, random_state=42
)
model2 = LinearRegression()
model2.fit(x_train, y_train)
y_test_pred = model2.predict(x_test)

print("Actual:",y_test)
print("Predicted:",np.round(y_test_pred, 2))
print("MSE:",round(mean_squared_error(y_test, y_test_pred), 4))
print("R2:",round(r2_score(y_test, y_test_pred), 4))