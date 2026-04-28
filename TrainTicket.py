avail = 0
seats = int(input("Seats required : "))
vip = input("VIP (YES/NO) : ")

if vip == "yes" or seats <= avail:
    print("Ticket confirmed")
else: 
    print("Waiting...")