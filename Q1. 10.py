# A machine learning model produces the following actual and predicted values:
# y = [3,5,7,9] and  y_hat = [2,6,8,10]
# Write a Python funtion to calculate the Mean Squared Error (MSE). The formula for MSE is 
# MSE = (1/n)*sum((y_i - y_hat_i)^2)

def mse(y,y_hat):
    total = 0
    for i in range(len(y)):
        total += (y[i] - y_hat[i]) **2
    return total/len(y)

y = [3,5,7,9]
y_hat = [2,6,8,10]
print("MSE",mse(y,y_hat))  