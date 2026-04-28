#you need to calculate the total bill based on the number of units*/
# 1 to 100 rs 1.5 per Unit
#for 101 to 200 unit rs 3.5 per unit
#remainning units rs 5 
#you need to add rs 50 as fixed charge, if the bill exceeds rs 2000 than add a surplus charge of 10% of the total bill

no_of_units = int(input("Number of Units : "))
bill = 50
if   no_of_units <=100:
    bill += no_of_units*1.5
elif  no_of_units <= 200:
    bill += 100*1.5 + (no_of_units - 100)*3.5 
else:
    bill += 100*1.5 + 200*3.5 + (no_of_units - 300)*5 

if bill > 2000:
    bill = bill * 1.1

print("Total billl : ", bill)