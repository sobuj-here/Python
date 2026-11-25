# Consider the marks of five students:
# 75,80,90,85.
# Write a Python to create a list, display the first and last elements, and a new mark of 95, and calculate the total and average marks.

marks = [75,80,90,85]
print("First:",marks[0],"Last:",marks[-1])
marks.append(95)
print("Updated:",marks)
print("Total:",sum(marks),"\nAverage:",sum(marks)/len(marks))