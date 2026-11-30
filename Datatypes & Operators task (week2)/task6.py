# Your application has these registered usernames:
# registered_users = ["ram", "sita", "hari", "gita"]
# Write a program that accepts a new username and checks:
# a) Whether the username is already registered.
# b) Whether it is available.


registered_users = ["ram", "sita", "hari", "gita"]

username = input("enter username: ")

print("is username already registered?: ", username in registered_users)

print("is username available?: ", username not in registered_users)
