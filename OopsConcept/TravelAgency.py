class TravelAgency:
    __regNo = 0
    __agencyName = ""
    __pakageType=""
    __price = 0
    __flightFacility = False

    def __init__(self,reg,name,type,price,facility):
        self.__regNo = reg
        self.__agencyName = name
        self.__pakageType = type
        self.__price = price
        self.__flightFacility = facility

    def getRegNo(self):
        return self.__regNo
    
    def setRegNo(self, reg):
        self.__regNo = reg

    def getname(self):
        return self.__agencyName
    
    def setname(self, name):
        self.__agencyName = name

    def gettype(self):
        return self.__pakageType

    def settype(self, type):
        self.__pakageType = type

    def getPrice(self):
        return self.__price
    
    def setPrice(self, price):
        self.__price = price

    def getfacility(self):
        return self.__flightFacility
    
    def setfacility(self, facility):
        self.__flightFacility = facility

class Solution:
    @staticmethod
    def findAgencyWithHighestPackagePrice(lst):
        max =  0
        for agency in lst : 
            if agency.getPrice() > max:
                max = agency.getPrice()
        return max
    

    @staticmethod
    def agencyDetailsForGivenIdAndType(lst,reg,type):
        for agency in lst:
            if agency.getfacility() and agency.getRegNo()== reg and agency.gettype()==type:
                return agency
            
        return None
    

if __name__ == "__main__":
    n = int(input())
    lst = []
    for i in range (n):
        reg = int(input())
        name = input()
        type = input()
        price = int(input())
        facility = bool(input())

        agency = TravelAgency(reg,name,type,price,facility)
        lst.append(agency)

    reg = int(input())
    type = input()


    print("--------------------------------\n Output\n -----------------------------------")
    max = Solution.findAgencyWithHighestPackagePrice(lst)
    agency = Solution.agencyDetailsForGivenIdAndType(lst,reg,type)

    print(max)
    print(agency.getname(), ":", agency.getPrice())


