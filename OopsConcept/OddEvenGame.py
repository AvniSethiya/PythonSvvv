num = int(input("Enter a no. : "))
even, odd = 0,0
while(num):
    if num%2==0:
        even+=1
    else:
        odd+=1

    num = int(input("Enter a no. : "))

print("Even count ", even)
print("Odd count ", odd)