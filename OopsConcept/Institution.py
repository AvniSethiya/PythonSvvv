class institution:
    __institutionId = 0
    __institutionName = ""
    __noofstudentsplaced = ""
    __noofstudentscleared = ""
    __location = ""
    __grade = ""

    def __init__(self, institutionId, institutionName,noofstudentsplaced,noofstudentscleared,location,grade):
        self.__institutionId = institutionId
        self.__institutionName =institutionName
        self.__noofstudentsplaced= noofstudentsplaced
        self.__noofstudentscleared = noofstudentscleared
        self.__location = location
        self.__grade = grade

    def getinstitutionId(self):
        return self.__institutionId
    def setinstitutionId(self, institutionId):
        self.__institutionId = institutionId

    def getinstitutionName(self):
        return self.__institutionName
    def setinstitutionName(self, institutionName):
        self.__institutionName = institutionName

    def getnoofstudentsplaced(self):
        return self.__noofstudentsplaced
    def setnoofstudentsplaced(self, noofstudentsplaced):
        self.__noofstudentsplaced = noofstudentsplaced
    
    def getnoofstudentscleared(self):
        return self.__noofstudentscleared
    def setnoofstudentscleared(self, noofstudentscleared):
        self.__noofstudentscleared = noofstudentscleared

    def getlocation(self):
        return self.__location
    def setlocation(self, location):
        self.__location = location

    def getgrade(self):
        return self.__grade
    def setgrade(self, grade):
        self.__grade = grade


class Solution : 
    @staticmethod
    def findNumClearanceByLoc(lst,location):
        sum = 0
        for l in lst:
            if l.getlocation() == location:
                sum += location.getnoofstudentscleared()
        return sum
    
    @staticmethod
    def updateInstitutionGrade(lst,institutionName):
        for l in lst : 
            if l == institutionName:
                




        