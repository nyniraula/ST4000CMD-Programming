momo = {"price": 150, "qty": 4}
pizza = {"price": 400, "qty": 2}
coke = {"price": 80, "qty": 3}

no_of_friends = 3
total_bal = 10000

total = (
    momo["price"] * momo["qty"]
    + pizza["price"] * pizza["qty"]
    + coke["price"] * coke["qty"]
)

discount = 10 if total > 1000 else 0
print(f"You get {discount} % discount.")

sub_total = total - ((discount / 100) * total)
print(f"Your subtotal after discount is {sub_total}")

net_total_after_vat = sub_total + ((13 / 100) * sub_total)
print(f"Net Total with vat is {net_total_after_vat} ")

split_amt_for_each = net_total_after_vat / no_of_friends
print(f"Each person splits {split_amt_for_each}")


# bonus qns:

print("Did customer order coke?", coke["qty"] > 0)
print("Does customer have enough money?", total_bal >= net_total_after_vat)

print("for 1001 each person splits: ", {1001 / 3})
