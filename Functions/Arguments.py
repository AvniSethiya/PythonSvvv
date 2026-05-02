#1. Positional arguments
# def profile(name,age):
#     print(name,age)

# profile("Aditya",24)

# print("======================================================================================")

#2. Default argument
# def profile(name,age,alive="yes"):
#     print("name : ",name)
#     print("age : ",age)
#     print("alive : ",name)

# print("======================================================================================")


# #3. Keyword argument
# def profile(name,age):
#      print("name : ",name)
#      print("age : ",age)
#      print(name,age)

# profile(age=24,name="Aditya")

# print("======================================================================================")

# #4. Multiple arguments
# def add(*num):
#     sum=0
#     for i in num:
#         sum+=i
#     print(sum)

# add(5)
# print("======================================================================================")

#5. Multiple Keyword arguments(** kwargs)
def profile(**data):
    for i in data:
        print(data[i])

profile(name="Prince",age=24,phone="6496894551")
