# Task 4:
# The system stores:
# stored_username = "ram"
# stored_password = "python123"
# The user enters a username and password.
# Write a program to check:
# a) Whether both username and password are correct.
# b) Whether the username is incorrect.
# c) Whether the password is incorrect.


stored_username = "ram"
stored_password = "python123"

username = input("enter username: ")
password = input("enter password: ")

# a)
print(
    "Are both username and password correct? :",
    username == stored_password and password == stored_password,
)


# b)
print("is username incorrect? :", username != stored_username)

# c)
print("is username incorrect? :", password != stored_password)
