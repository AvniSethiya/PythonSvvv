#find the longest subarray with sum <= k 
#[1,2,1,0,1,1,0]   k = 4
lst = eval(input("Array : "))               #Sliding window imp question
k = int(input("K : "))        
l = 0
sum , max = 0,0
for r in range(len(lst)):
    sum+= lst[r]
    if sum <= k and r-l+1 > max:
        max = r-l+1
    while sum > k:
         sum -= lst[l]
         l +=1
print(max)

