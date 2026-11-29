total_payment = float(input("Enter Your Total Project Payment: "))
tds = total_payment*10/100
p_fees = total_payment*2/100
deducation = tds+p_fees
total = total_payment-deducation
print(f"Your Final Amount: ₹{total}")