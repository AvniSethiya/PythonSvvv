class Bank:
    __accno = 0       # private variable is made by using double underscore
    __name = ""
    __balance = 0

    def __init__(self,accno,name,bal):  # constructor to initialize values
        self.__accno = accno
        self.__name = name
        self.__balance = bal

    def getaccno(self):      # function to get values of account variable
        return self.__accno
    
    def setaccno(self,accno):
        self.__accno = accno
    
    def getname(self):       
        return self.__name
    
    def setname(self,name):
        self.__name = name
    
    def getbalance(self):     
        return self.__balance
    
    def setbalance(self,bal):  # set function does not return value
        self.__balance = bal

b = Bank(234455, "Avni", 57540)
print(b.getaccno())
b.setaccno(356574)        
# b.__accno = 100       ---------->>>we cannot change the value of private varible directly we need to use "set" function   
print(b.getaccno())
print(b.getname())
print(b.getbalance())


print(b._Bank__accno)   # name mangling 
