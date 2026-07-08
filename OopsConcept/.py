#Find the longest subarray with sum = k
lst = eval(input("Array : "))
k = int(input("K : "))
sum = 0
max = 0
l = 0

for i in range(len(lst)):
    sum+=lst[i]

    while sum > k:
        sum -= lst[l] 
        l+=1
    if sum == k and i-l+1 > max : 
        max = i-l+1
    

print (max)  

