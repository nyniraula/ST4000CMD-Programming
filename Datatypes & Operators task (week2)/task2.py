# Task 2:
# A student receives the following marks:
# a) Python = 75
# b) Mathematics = 65
# c) Database = 80
# d) Networking = 45
# Write a program to:
# 1. Calculate total marks.
# 2. Calculate the average.
# 3. Check whether the average is greater than or equal to 40.
# 4. Check whether the student scored more than 70 in Python.
# 5. Check whether the student scored below 50 in Networking.

python = 75
math = 65
database = 80
networking = 45

total_marks = python + math + database + networking
average_marks = total_marks / 4

print("average is greater or equal to 40", average_marks >= 40)
print("did student score more than 70 in python", python > 70)
print("did student score below 50 in networking", networking < 50)
