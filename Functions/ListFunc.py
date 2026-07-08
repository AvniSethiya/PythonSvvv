lst = [10,20,30]     #l and lst are referencing to the same memory
l = lst           #if we made any change in l it will reflect on lst also
l[0]=15
print(l)
print(lst)

p = [15,25,35]
q = list(p)    # it will create a copy of p and assign it to q 
q[0] = 45      
print(q)
print(p)

# a = list(input("Enter  a list : "))
# print(a)

# b = eval(input("Enter  a list : "))
# print(type(b))

#--------------------------------------------------------------------------------------#

#FUNCTIONS IN LIST
lst = [20,10]
lst.append(30) #adds element at end
lst.insert(2,25) #adds element at specified index
lst.extend([40,50,60])  #extends the collections in list
print(lst)
# lst.pop(2)    #deletes the specified index
# lst.remove(40) #deletes specific data
# print(lst)
# del lst[0:2]  #slice deleting
# lst.clear()
# print(lst)

lst.sort()
print(lst)
lst.sort(reverse= True)
print(lst)

lst2= [4,8,6,2,9,1,7]
lst3 = sorted(lst2)  
lst4 = sorted(lst2,reverse=True)
print(lst2)
print(lst3)
print(lst4)

lst5 = [1,2,3,4]
print(lst5*2)


     