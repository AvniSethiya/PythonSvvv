withdraw = int(input("Enter amount : "))
balance = int(input("Enter account balance : "))
if withdraw > (balance - 1000):
    print("Transaction failed!! minimum cost voilation")
if balance > 1000:

    if balance >= withdraw :
        balance -= withdraw
        print("withdraw amount : ", withdraw)
        print("Remaining balance : ", balance)
    else:
        print("Transaction failed !!")
else: 
    print("Transaction Failed, minimun balance : ", balance)

   
