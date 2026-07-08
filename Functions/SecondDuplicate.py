# lst = eval(input("Enter list : "))
# a = int(input("Enter no. : "))
# c = 3
# for i in range(len(lst)):
#     if lst[i] == a:
#         c-=1
#     if c==0:
#         print(i)
#         break
# else:
#     print("Not exist")

lst = eval(input("Enter list : "))
ele = int(input("Enter no.:"))
for i in range(len(lst)-1,-1,-1):
    if lst[i] == ele:
        lst.pop(i)
print(lst)


# lst2 = eval(input("Enter list : "))
# items = 0 
# for i in range(len(lst2)):
