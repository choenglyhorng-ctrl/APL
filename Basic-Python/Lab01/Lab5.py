EXCHANGE__RATE = 4100

amount_usd = float(input("Enter the amount in USD : "))
amount_riel = amount_usd * EXCHANGE__RATE

print(f"Total amount : {amount_riel : ,.2f} KHR")