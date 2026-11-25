# Consider the dataset 
# X = [2,4,6,8,10]
# Write a Python program to calculate the square of each observation using a for loop.

X = [2,4,6,8,10]
squares = []
for x in X:
    squares.append(x**2)
print("Original:",X)
print("Squares:",squares)