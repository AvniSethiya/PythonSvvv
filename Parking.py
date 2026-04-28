no_of_hours = float(input("Hours spend : "))
bill = 0
if no_of_hours <= 2:
    bill = no_of_hours*100
elif no_of_hours <=5:
    bill = 2*100+(no_of_hours - 2)* 50
else:
    bill = 2*100 + 3*50 + (no_of_hours - 5)*25

print("Total bill : ", bill)     


#you need to calculate the total bill based on the number of units*/
# 1 to 100 rs 1.5 per Unit4
#for 101 to 300 unit rs 3.5 per unit
#remainning units rs 5 
#you need to add rs 50 as fixed charge, if the bill exceeds rs 2000 than add a surplus charge of 10% of the total bill