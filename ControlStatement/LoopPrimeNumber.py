# n= int(input("Enter the last range : "))
# for i in range(2,n+1):
#     for j in range(2,(i//2)+1):
#         if i%j==0:
#             break
#     else:
#         print(i)

n= int(input("Enter the last range : "))
sum = 0
for i in range(2,n+1):
    for j in range(2,(i//2)+1):
        if i%j==0:
            break

    else:
        print(i)
        sum+=i
print("sum of prime number : ",sum)

