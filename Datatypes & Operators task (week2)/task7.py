# Task 7:
# There are 52 students in a class, and each bench can seat 3 students. Write a
# Python program to calculate and print:
# a) How many benches are completely full?
# b) How many students are left over in the incomplete bench?
# c) How many additional students are needed to make a complete group of 3 on the
# last bench?

students = 52
bench_capacity = 3

benches_completely_full = students // bench_capacity
print("benches completely full:", benches_completely_full)

students_leftover = students % bench_capacity
print("Students leftover", students % bench_capacity)

additional_students_to_complete_group = 3 - students_leftover
print(
    "Additional students required to complete group of 3 is",
    additional_students_to_complete_group,
)
