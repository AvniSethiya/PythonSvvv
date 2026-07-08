#WAP to find second largest and third smallest number in a list of element

# lst = eval(input("Enter the list : "))
# print(lst)
# # lst.sort()
# # print("second largest : ",lst[3])
# # print("Third smallest  :",lst[2])
# large=lst[0]
# second = lst[0]
# for i in lst : 
#     if i > large:
#         second = large
#         largest = i 
#     else:
#         if i > second:
#             second = i
# print(second) 


# lst2 = eval(input('enter the list: '))
# min, smin, tmin = math.inf, math.inf, math.inf
# for i  in lst2 :
#     if i < min:
#         tmin = smin
#         smin = min 
#         min = i
#     elif i < smin:
#         tmin = smin
#         min = i
#     else :
#         tmin = i 
# print(tmin)

# lst3 = eval(input("Enter the list : "))
# k = int(input("Enter k : "))
# m = int(input("Enter m : "))

# def clockWise():
#     lst = lst3[k:]+lst3[:k]      #clock-wise rotation of list elements
#     print(lst3)

# def anticlockise():
#     for i in range(k):
#         item = lst3.pop()        #anticlock-wise rotation of list elements
#         lst3.insert(0,item)

#     print(lst3)

# def anticlockwiseConstant():
#     for i in range(k):
#         item = lst3.pop()        #anticlock-wise rotation of list elements
#         lst3.insert(0,item)

#     print(lst3)


# clockWise()
# anticlockise()
# anticlockwiseConstant()




