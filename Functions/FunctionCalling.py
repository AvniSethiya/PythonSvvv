def update(v):   # Call by value for mutable datatype
    v =10
    print(v)

v=5
update(v)
print(v)

def update(lst):
    lst[0]=21

lst = [10,20,30,40,50]
update(lst)
print(lst)