def update(v):   # Call by value for immutable datatype
    v =10
    print(v)

v=5
update(v)
print(v)

def update(lst):
    lst[0]=21                   #Call by reference for mutable datatype

lst = [10,20,30,40,50]
update(lst)
print(lst)