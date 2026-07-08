amount = int(input("Enter the amount: "))
Location = input("Location Mismatch(yes/no): ")
no_of_transaction = int(input("Enter number of transaction : "))

if amount > 50000 and Location == "yes":
    print("Fraud Detection")
