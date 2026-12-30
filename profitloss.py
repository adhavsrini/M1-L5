actualcost = float(input("Enter the actual cost: "))
sellingprice = float(input("Enter the selling price: "))
profit = sellingprice - actualcost
print("Profit:", profit)
if profit > 0:
    print("You made a profit.")
else:
    print("You incurred a loss.")