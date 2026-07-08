class Bank:
    acc_no = 0        #default values
    name = ""

    def __init__(self, acc_no, name):      #constructor use dto initialize values    
        self.acc_no =  acc_no
        self.name = name

    def show(self):              # A function to show details
        print("Account number : ",self.acc_no)
        print("Name : ",self.name)

b = Bank(598800, "Avni sethiya")     # object of the class
b2 = Bank(234400,"Mahi sethiya")
print(b.name)
b.show()
b2.show()
print(b2.name)       