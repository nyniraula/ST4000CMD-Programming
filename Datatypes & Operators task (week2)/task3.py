# Task 3:
# A teacher has 97 chocolates.
# There are 12 students.
# Write a program to:
# 1. Find how many chocolates each student receives.
# 2. Find how many chocolates remain

chocolates = 97
students = 12

print(f"Each student gets {chocolates // students} chocolates")
print(f"{chocolates % students} remain")
