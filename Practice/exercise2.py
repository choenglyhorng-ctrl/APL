'''
interest rate = 3%/year

    calculate total

    if principle = 600 that total_interest = ?

'''

interest_rate = 5.6/12
monthly = 50
total = 0

for i in range(1,13):
    total += monthly
    total_rate = (total*interest_rate)/100
    

print("Total-rate : ", total_rate)
print("Total Per_year : ", total)
print("Total Saving : ", total+total_rate)

