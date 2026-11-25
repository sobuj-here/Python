# Write a Python program to assign grades according to the following conditions:
# 80 or above: A
# 60-79: B
# 40-59: C
# Below 40: F

marks = 75

if marks >= 80:
    print("A") 
elif marks >= 60:
    print("B")
elif marks >= 40:
    print("C")
else:
    print("F")