lst = [5,3,2,6,7,1,9,]
key = input("Enter the element: ")
for i in range(len(lst)):
    if  lst[i] == key:
        print("Element found in position ",i+1)
        break
    else:
      
        print("Element not found")
        
    