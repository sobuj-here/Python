# Write a Python function to calculate the arithmetic mean of a list of observations.

def mean(data):
    return sum(data)/len(data)
values = [10,20,30,40,50]
print("Mean:",mean(values))