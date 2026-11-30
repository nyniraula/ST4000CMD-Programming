# Task 1.
# A customer buys:
# a) 3 packets of noodles at Rs. 25 each
# b) 2 bottles of juice at Rs. 80 each
# c) 1 packet of biscuits at Rs. 120
# Write a program to:
# 1. Calculate the total price of each product.
# 2. Calculate the grand total.
# 3. Check whether the customer has Rs. 500.
# 4. Calculate the remaining money if they can pay.
# 5. Calculate how much money they are short if they cannot pay.

user_bal = 1000

qty_noodles = 3
price_noodles = 25

qty_bottles = 2
price_bottles = 80

qty_biscuits = 1
price_biscuits = 120

total_noodles = qty_noodles * price_noodles
total_bottles = qty_bottles * price_bottles
total_biscuits = qty_biscuits * price_biscuits

grand_total = total_noodles + total_bottles + total_biscuits

print("does user have rs 500", user_bal >= 500)

if user_bal >= grand_total:
    remaining_money = user_bal - grand_total
    print(remaining_money)
else:
    money_short = grand_total - user_bal
    print(money_short)
