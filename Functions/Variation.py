
#No return No argument
def greet():
    print("Good Morning")    

greet()
print("---------------------------------------------------------------------------------------------------")


#No return With argument
def greet(name):
    print(name,"Good Morning")    

greet("Avni")
print("--------------------------------------------------------------------------------------------------")

#With return No argument
def greet():
    return "sab badhiyaa"  

name=greet()
print(name)
print("--------------------------------------------------------------------------------------------------")


#With return With argument
def greet(name):
    return "very good morning " +name    

name = greet("Avni")
print(name)
print("--------------------------------------------------------------------------------------------------")

