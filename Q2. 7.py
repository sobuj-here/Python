# Cteate a bar chart showing the examination marks of five students.

import matplotlib.pyplot as plt

students = ["A","B","C","D","E"]
marks = [65,75,85,70,90]

plt.bar(students,marks)
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Students Examination Marks")
plt.show()