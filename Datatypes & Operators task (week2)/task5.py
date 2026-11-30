# Task 5:
# A shopping application offers:
# a) 10% discount if the bill is Rs. 5,000 or more.
# b) Free delivery if the bill is Rs. 2,000 or more.
# c) An additional membership benefit if the customer is a member.
# Write a program to check:
# 1. Whether the customer qualifies for the discount.
# 2. Whether free delivery is available.
# 3. Whether the customer is a member.
# 4. Whether the customer qualifies for at least one benefit


shopping_bill = 7000
has_membership = True

gets_discount = shopping_bill >= 5000
print("Does customer qualify for discount? : ", gets_discount)

free_delivery = shopping_bill >= 2000
print("Does customer qualify for free delivery? : ", free_delivery)

print("is customer a member", has_membership)

print(
    "Does customer qualify for atleast one benefit?: ",
    gets_discount or free_delivery or has_membership,
)
